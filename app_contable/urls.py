from django.urls import path

# =========================
# MÓDULO 1 — HOME / HOLDING
# =========================
from app_contable.views.views_operaciones import home

# =========================
# MÓDULOS 2 a 16 — OPERACIONES
# =========================
from app_contable.views.views_operaciones import (
    lista_empresas,
    crear_empresa,
    menu_empresa,
    editar_empresa,
    eliminar_empresa,
    lista_cuentas,
    editar_cuenta,
    lista_auxiliares,
    lista_asientos,
    crear_asiento,
    ver_asiento,
    eliminar_asiento,
    balance_general,
    libro_mayor,
    exportar_balance_pdf,
)

# =========================
# MÓDULOS 17 y 18 — SII
# =========================
from app_contable.views.views_importaciones import (
    importar_sii_compras,
    validar_importacion_compras,
)

app_name = "app_contable"

urlpatterns = [

    # MÓDULO 1: Home Principal
    path("", home, name="home"),

    # MÓDULOS 2–6: Gestión de Empresas (Nivel Holding)
    path("admin/empresas/listado/", lista_empresas, name="lista_empresas"),
    path("admin/empresas/registro-nuevo/", crear_empresa, name="crear_empresa"),
    path("workspace/<int:empresa_id>/dashboard/", menu_empresa, name="menu_empresa"),
    path("workspace/<int:empresa_id>/perfil-empresa/editar/", editar_empresa, name="editar_empresa"),
    path("workspace/<int:empresa_id>/perfil-empresa/eliminar/", eliminar_empresa, name="eliminar_empresa"),

    # MÓDULOS 7–9: Catálogos y Plan de Cuentas
    path("workspace/<int:empresa_id>/catalogo/cuentas/", lista_cuentas, name="lista_cuentas"),
    path("workspace/<int:empresa_id>/catalogo/cuentas/editar/<int:cuenta_id>/", editar_cuenta, name="editar_cuenta"),
    path("workspace/<int:empresa_id>/catalogo/auxiliares/", lista_auxiliares, name="lista_auxiliares"),

    # MÓDULOS 10–13: Contabilidad y Libro Diario
    path("workspace/<int:empresa_id>/contabilidad/libro-diario/", lista_asientos, name="lista_asientos"),
    path("workspace/<int:empresa_id>/contabilidad/comprobante/crear/", crear_asiento, name="crear_asiento"),
    path("workspace/<int:empresa_id>/contabilidad/comprobante/detalle/<int:asiento_id>/", ver_asiento, name="ver_asiento"),
    path("workspace/<int:empresa_id>/contabilidad/comprobante/eliminar/<int:asiento_id>/", eliminar_asiento, name="eliminar_asiento"),

    # MÓDULOS 14–16: Estados Financieros y Reportes (Balance 8 Columnas)
    path("workspace/<int:empresa_id>/estados-financieros/balance-tributario/", balance_general, name="balance_general"),
    path("workspace/<int:empresa_id>/contabilidad/libro-mayor/", libro_mayor, name="libro_mayor"),
    path("workspace/<int:empresa_id>/exportar/pdf/balance/", exportar_balance_pdf, name="exportar_balance_pdf"),

    # MÓDULOS 17–18: Importaciones SII
    path("workspace/<int:empresa_id>/importar/sii-compras/", importar_sii_compras, name="importar_sii_compras"),
    path("workspace/<int:empresa_id>/importar/sii-compras/validar/", validar_importacion_compras, name="validar_importacion_compras"),
]