from django.contrib import admin
from django.db.models import Sum

from .models import (
    Empresa,
    Cuenta,
    Auxiliar,
    CabeceraAsiento,
    DetalleAsiento,
)

# ==========================================================
# EMPRESA
# ==========================================================

@admin.register(Empresa)
class EmpresaAdmin(admin.ModelAdmin):
    list_display = (
        "nombre",
        "rut",
        "giro",
        "representante_legal",
        "fecha_creacion",
    )
    search_fields = ("nombre", "rut")
    ordering = ("nombre",)
    readonly_fields = ("fecha_creacion",)


# ==========================================================
# CUENTA CONTABLE
# ==========================================================

@admin.register(Cuenta)
class CuentaAdmin(admin.ModelAdmin):
    list_display = (
        "codigo",
        "nombre",
        "tipo",
        "nivel",
        "empresa",
    )
    list_filter = ("empresa", "tipo")
    search_fields = ("codigo", "nombre")
    ordering = ("empresa", "codigo")


# ==========================================================
# AUXILIAR
# ==========================================================

@admin.register(Auxiliar)
class AuxiliarAdmin(admin.ModelAdmin):
    list_display = (
        "rut",
        "nombre",
        "empresa",
        "cuenta_gasto_predeterminada",
    )
    list_filter = ("empresa",)
    search_fields = ("rut", "nombre")
    ordering = ("empresa", "nombre")


# ==========================================================
# DETALLE ASIENTO INLINE
# ==========================================================

class DetalleAsientoInline(admin.TabularInline):
    model = DetalleAsiento
    extra = 1
    autocomplete_fields = ("cuenta", "auxiliar")

    def has_change_permission(self, request, obj=None):
        # Permite editar SOLO al crear el asiento
        return obj is None

    def has_delete_permission(self, request, obj=None):
        return obj is None


# ==========================================================
# CABECERA ASIENTO
# ==========================================================

@admin.register(CabeceraAsiento)
class CabeceraAsientoAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "fecha",
        "empresa",
        "glosa_resumida",
        "tipo_asiento",
        "folio",
        "total_debe",
        "total_haber",
    )

    list_filter = ("empresa", "tipo_asiento", "fecha")
    search_fields = ("glosa", "folio")
    date_hierarchy = "fecha"
    ordering = ("-fecha", "-id")

    inlines = [DetalleAsientoInline]

    def get_readonly_fields(self, request, obj=None):
        # Al crear → editable
        # Luego → libro legal
        if obj:
            return (
                "empresa",
                "fecha",
                "glosa",
                "tipo_asiento",
                "folio",
                "creado_en",
            )
        return ()

    def has_delete_permission(self, request, obj=None):
        return False

    @admin.display(description="Glosa")
    def glosa_resumida(self, obj):
        return obj.glosa[:60]

    @admin.display(description="Debe")
    def total_debe(self, obj):
        return obj.detalles.aggregate(
            total=Sum("debe")
        )["total"] or 0

    @admin.display(description="Haber")
    def total_haber(self, obj):
        return obj.detalles.aggregate(
            total=Sum("haber")
        )["total"] or 0


# ==========================================================
# DETALLE ASIENTO (VISTA SOLO LECTURA)
# ==========================================================

@admin.register(DetalleAsiento)
class DetalleAsientoAdmin(admin.ModelAdmin):
    list_display = (
        "asiento",
        "cuenta",
        "auxiliar",
        "debe",
        "haber",
    )
    list_filter = ("cuenta",)
    search_fields = (
        "cuenta__codigo",
        "cuenta__nombre",
        "auxiliar__nombre",
    )
    readonly_fields = (
        "asiento",
        "cuenta",
        "auxiliar",
        "debe",
        "haber",
    )

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
