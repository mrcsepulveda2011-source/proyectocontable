import pandas as pd
from decimal import Decimal
from datetime import datetime

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import transaction

from ..models import (
    Empresa,
    Cuenta,
    CabeceraAsiento,
    DetalleAsiento,
    Auxiliar,
)

def limpiar_rut(rut_sucio):
    """Limpia RUT de puntos, guiones y espacios para estandarizar."""
    if not rut_sucio:
        return ""
    return str(rut_sucio).strip().replace(".", "").replace("-", "").upper()

# ==========================================================
# PASO 1: CARGA Y DETECCIÓN
# ==========================================================
def importar_sii_compras(request, empresa_id):
    empresa = get_object_or_404(Empresa, id=empresa_id)
    
    if request.method == "POST" and request.FILES.get("archivo_excel"):
        try:
            df = pd.read_excel(request.FILES["archivo_excel"])
            df.columns = df.columns.str.strip()
            
            # Guardamos datos en sesión para no re-leer el archivo
            request.session['datos_excel_sii'] = df.to_dict(orient="records")
            
            # PASO 3 (PRE-CHEQUEO): Buscar Auxiliares que no existen en la BD
            ruts_excel = [limpiar_rut(r) for r in df['Rut Emisor'].unique()]
            ruts_en_db = Auxiliar.objects.filter(
                empresa=empresa, 
                rut__in=ruts_excel
            ).values_list('rut', flat=True)
            
            aux_nuevos = []
            for _, row in df.iterrows():
                r_limpio = limpiar_rut(row['Rut Emisor'])
                if r_limpio not in ruts_en_db and not any(a['rut'] == r_limpio for a in aux_nuevos):
                    aux_nuevos.append({
                        'rut': r_limpio,
                        'nombre': str(row['Razón Social']).strip()
                    })
            
            request.session['aux_nuevos_sii'] = aux_nuevos
            return redirect("app_contable:validar_importacion_compras", empresa_id=empresa.id)
            
        except Exception as e:
            messages.error(request, f"Error al leer Excel: {str(e)}")
            
    return render(request, "app_contable/importar_sii.html", {"empresa": empresa, "tipo": "COMPRAS"})

# ==========================================================
# PASOS 2, 3 Y 4: VALIDACIÓN Y GRABACIÓN FINAL
# ==========================================================
def validar_importacion_compras(request, empresa_id):
    empresa = get_object_or_404(Empresa, id=empresa_id)
    datos_excel = request.session.get('datos_excel_sii', [])
    aux_nuevos = request.session.get('aux_nuevos_sii', [])
    cuentas_gasto = Cuenta.objects.filter(empresa=empresa, tipo="GASTO").order_by("codigo")

    if request.method == "POST":
        # PASO 2: Periodo
        mes = int(request.POST.get("mes"))
        anio = int(request.POST.get("anio"))
        
        try:
            with transaction.atomic():
                # PASO 3: Guardar Auxiliares con su cuenta de gasto
                for aux in aux_nuevos:
                    cta_id = request.POST.get(f"cuenta_gasto_{aux['rut']}")
                    if cta_id:
                        Auxiliar.objects.create(
                            empresa=empresa,
                            rut=aux['rut'],
                            nombre=aux['nombre'],
                            cuenta_gasto_predeterminada_id=cta_id
                        )

                # PASO 4: Grabación Masiva (Filtro Duplicados: Folio + RUT)
                # Buscamos cuentas de control (Asegúrate que estos códigos existan en tu Plan)
                try:
                    cta_iva = Cuenta.objects.get(empresa=empresa, codigo="110106") 
                    cta_prov = Cuenta.objects.get(empresa=empresa, codigo="210201")
                except Cuenta.DoesNotExist as e:
                    raise Exception(f"Falta configurar cuenta técnica: {str(e)}")

                procesados = 0
                omitidos = 0

                for row in datos_excel:
                    folio = str(row['Folio']).strip()
                    r_emisor = limpiar_rut(row['Rut Emisor'])
                    
                    # Verificación de duplicidad real
                    existe = CabeceraAsiento.objects.filter(
                        empresa=empresa,
                        glosa__icontains=f"Folio {folio}",
                        detalles__auxiliar__rut=r_emisor
                    ).exists()

                    if existe:
                        omitidos += 1
                        continue

                    # Creación del Asiento
                    asiento = CabeceraAsiento.objects.create(
                        empresa=empresa,
                        fecha=datetime(anio, mes, 1).date(),
                        glosa=f"Centralización Compra SII - Folio {folio} - {row['Razón Social']}"
                    )
                    
                    aux_obj = Auxiliar.objects.get(empresa=empresa, rut=r_emisor)
                    neto = Decimal(str(row.get('Monto Neto', 0)))
                    iva = Decimal(str(row.get('Monto IVA', 0)))
                    total = Decimal(str(row.get('Monto Total', 0)))

                    # Detalle 1: Gasto (Al debe)
                    DetalleAsiento.objects.create(
                        asiento=asiento, cuenta=aux_obj.cuenta_gasto_predeterminada,
                        auxiliar=aux_obj, debe=neto, haber=0
                    )
                    # Detalle 2: IVA Crédito (Al debe)
                    DetalleAsiento.objects.create(
                        asiento=asiento, cuenta=cta_iva, debe=iva, haber=0
                    )
                    # Detalle 3: Proveedores (Al haber)
                    DetalleAsiento.objects.create(
                        asiento=asiento, cuenta=cta_prov, 
                        auxiliar=aux_obj, debe=0, haber=total
                    )
                    procesados += 1

                # Limpieza de sesión
                request.session.pop('datos_excel_sii', None)
                request.session.pop('aux_nuevos_sii', None)
                
                messages.success(request, f"Proceso terminado. {procesados} asientos creados. {omitidos} duplicados saltados.")
                return redirect("app_contable:lista_asientos", empresa_id=empresa.id)

        except Exception as e:
            messages.error(request, f"Error en procesamiento: {str(e)}")

    return render(request, "app_contable/validar_importacion.html", {
        "empresa": empresa,
        "auxiliares": aux_nuevos,
        "cuentas_gasto": cuentas_gasto
    })