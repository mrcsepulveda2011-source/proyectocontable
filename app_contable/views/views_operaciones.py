# app_contable/views/views_operaciones.py
# =====================================================
# VISTAS OPERACIONES CONTABLES
# ALINEADO 1:1 CON app_contable/urls.py
# OBJETIVO: LEVANTAR SISTEMA SIN ERRORES
# =====================================================

from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404

from app_contable.models import Empresa


# =====================================================
# MÓDULO 1 y 2 — HOME / LISTA EMPRESAS
# =====================================================

def home(request):
    # CAMBIO REAL: usar template en vez de HttpResponse
    return render(request, "app_contable/home.html")

# Alias semántico
lista_empresas = home


# =====================================================
# MÓDULO 3 — CREAR EMPRESA
# =====================================================

def crear_empresa(request):
    if request.method == "POST":
        # Extrae datos directamente del POST según tu models.py
        nombre = request.POST.get('nombre')
        rut = request.POST.get('rut')
        giro = request.POST.get('giro')
        direccion = request.POST.get('direccion')
        ciudad = request.POST.get('ciudad')
        rep_legal = request.POST.get('representante_legal')
        contador = request.POST.get('contador')

        if nombre and rut:
            Empresa.objects.create(
                nombre=nombre,
                rut=rut,
                giro=giro,
                direccion=direccion,
                ciudad=ciudad,
                representante_legal=rep_legal,
                contador=contador
            )
            return HttpResponse("Empresa guardada con éxito.")
        return HttpResponse("Error: Nombre y RUT son obligatorios.")

    # Renderiza la plantilla que ya tienes en tu estructura
    return render(request, 'app_contable/empresa_form.html')

# =====================================================
# MÓDULO 4 — MENÚ EMPRESA
# =====================================================

def menu_empresa(request, empresa_id):
    empresa = get_object_or_404(Empresa, id=empresa_id)
    return HttpResponse(f"Menú empresa: {empresa.nombre}")


# =====================================================
# MÓDULO 5 — EDITAR EMPRESA
# =====================================================

def editar_empresa(request, empresa_id):
    empresa = get_object_or_404(Empresa, id=empresa_id)
    return HttpResponse(f"Editar empresa: {empresa.nombre}")


# =====================================================
# MÓDULO 6 — ELIMINAR EMPRESA
# =====================================================

def eliminar_empresa(request, empresa_id):
    empresa = get_object_or_404(Empresa, id=empresa_id)
    return HttpResponse(f"Eliminar empresa: {empresa.nombre}")


# =====================================================
# MÓDULO 7 — LISTA CUENTAS
# =====================================================

def lista_cuentas(request, empresa_id):
    empresa = get_object_or_404(Empresa, id=empresa_id)
    return HttpResponse(f"Lista de cuentas — {empresa.nombre}")


# =====================================================
# MÓDULO 8 — EDITAR CUENTA
# =====================================================

def editar_cuenta(request, empresa_id, cuenta_id):
    return HttpResponse(
        f"Editar cuenta {cuenta_id} — Empresa {empresa_id}"
    )


# =====================================================
# MÓDULO 9 — LISTA AUXILIARES
# =====================================================

def lista_auxiliares(request, empresa_id):
    return HttpResponse(f"Lista auxiliares — Empresa {empresa_id}")


# =====================================================
# MÓDULO 10 — LISTA ASIENTOS (LIBRO DIARIO)
# =====================================================

def lista_asientos(request, empresa_id):
    return HttpResponse(f"Libro diario — Empresa {empresa_id}")


# =====================================================
# MÓDULO 11 — CREAR ASIENTO
# =====================================================

def crear_asiento(request, empresa_id):
    return HttpResponse(f"Crear asiento — Empresa {empresa_id}")


# =====================================================
# MÓDULO 12 — VER ASIENTO
# =====================================================

def ver_asiento(request, empresa_id, asiento_id):
    return HttpResponse(
        f"Ver asiento {asiento_id} — Empresa {empresa_id}"
    )


# =====================================================
# MÓDULO 13 — ELIMINAR ASIENTO
# =====================================================

def eliminar_asiento(request, empresa_id, asiento_id):
    return HttpResponse(
        f"Eliminar asiento {asiento_id} — Empresa {empresa_id}"
    )


# =====================================================
# MÓDULO 14 — BALANCE GENERAL
# =====================================================

def balance_general(request, empresa_id):
    return HttpResponse(f"Balance general — Empresa {empresa_id}")


# =====================================================
# MÓDULO 15 — LIBRO MAYOR
# =====================================================

def libro_mayor(request, empresa_id):
    return HttpResponse(f"Libro mayor — Empresa {empresa_id}")


# =====================================================
# MÓDULO 16 — EXPORTAR BALANCE PDF
# =====================================================

def exportar_balance_pdf(request, empresa_id):
    return HttpResponse(f"Exportar balance PDF — Empresa {empresa_id}")
