# app_contable/views/__init__.py
# =====================================================
# EXPORTADOR OFICIAL DE VISTAS
# REGLA: SOLO FUNCIONES QUE EXISTEN REALMENTE
# ALINEADO 1:1 CON urls.py
# =====================================================

# -------------------------------
# OPERACIONES CONTABLES
# -------------------------------

from .views_operaciones import (

    # MÓDULO 1
    home,

    # MÓDULO 2
    lista_empresas,

    # MÓDULO 3
    crear_empresa,

    # MÓDULO 4
    menu_empresa,

    # MÓDULO 5
    editar_empresa,

    # MÓDULO 6
    eliminar_empresa,

    # MÓDULO 7
    lista_cuentas,

    # MÓDULO 8
    editar_cuenta,

    # MÓDULO 9
    lista_auxiliares,

    # MÓDULO 10
    lista_asientos,

    # MÓDULO 11
    crear_asiento,

    # MÓDULO 12
    ver_asiento,

    # MÓDULO 13
    eliminar_asiento,

    # MÓDULO 14
    balance_general,

    # MÓDULO 15
    libro_mayor,

    # MÓDULO 16
    exportar_balance_pdf,
)

# -------------------------------
# IMPORTACIONES / SII
# -------------------------------

from .views_importaciones import (

    # MÓDULO 17
    importar_sii_compras,

    # MÓDULO 18
    validar_importacion_compras,
)

# =====================================================
# FIN DEL EXPORTADOR
# =====================================================
