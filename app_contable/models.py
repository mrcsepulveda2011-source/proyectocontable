from django.db import models
from django.utils import timezone

# ==========================================================
# 1. EMPRESA
# ==========================================================
class Empresa(models.Model):
    nombre = models.CharField(max_length=150)
    rut = models.CharField(max_length=15, unique=True)
    giro = models.CharField(max_length=255, blank=True, null=True)
    direccion = models.CharField(max_length=255, blank=True, null=True)
    ciudad = models.CharField(max_length=100, blank=True, null=True)

    # Datos legales para firmas automáticas en Reportes
    representante_legal = models.CharField(max_length=150, blank=True, null=True)
    contador = models.CharField(max_length=150, blank=True, null=True)
    
    fecha_creacion = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = "Empresa"
        verbose_name_plural = "Empresas"
        ordering = ['nombre']

    def __str__(self):
        return f"{self.nombre} ({self.rut})"


# ==========================================================
# 2. CUENTA CONTABLE
# ==========================================================
class Cuenta(models.Model):
    # Tipos para Balance Tributario (8 Columnas)
    TIPO_CHOICES = (
        ("ACTIVO", "Activo"),
        ("PASIVO", "Pasivo"),
        ("PATRIMONIO", "Patrimonio"),
        ("INGRESO", "Ganancia"),
        ("GASTO", "Perdida"),
    )

    empresa = models.ForeignKey(
        Empresa, 
        on_delete=models.CASCADE, 
        related_name="cuentas" # Related name mandatorio
    )
    codigo = models.CharField(max_length=20)
    nombre = models.CharField(max_length=150)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    nivel = models.PositiveIntegerField(default=1)

    class Meta:
        unique_together = ("empresa", "codigo")
        ordering = ("codigo",) # Vital para Plan de Cuentas

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"


# ==========================================================
# 3. AUXILIAR (Clientes / Proveedores)
# ==========================================================
class Auxiliar(models.Model):
    empresa = models.ForeignKey(
        Empresa, 
        on_delete=models.CASCADE, 
        related_name="auxiliares" # Related name mandatorio
    )
    rut = models.CharField(max_length=15)
    nombre = models.CharField(max_length=150)
    
    cuenta_gasto_predeterminada = models.ForeignKey(
        Cuenta, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name="auxiliares_cuenta"
    )

    class Meta:
        unique_together = ("empresa", "rut")
        ordering = ['nombre']

    def __str__(self):
        return f"{self.nombre} ({self.rut})"


# ==========================================================
# 4. CABECERA ASIENTO (Libro Diario)
# ==========================================================
class CabeceraAsiento(models.Model):
    empresa = models.ForeignKey(
        Empresa, 
        on_delete=models.CASCADE, 
        related_name="asientos" # Related name mandatorio
    )
    fecha = models.DateField(default=timezone.now)
    glosa = models.CharField(max_length=255)
    tipo_asiento = models.CharField(max_length=30, default="MANUAL")
    folio = models.CharField(max_length=30, blank=True, null=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Asiento"
        verbose_name_plural = "Asientos"
        ordering = ['-fecha', '-id']

    def __str__(self):
        return f"Asiento {self.id} - {self.fecha} ({self.empresa.nombre})"


# ==========================================================
# 5. DETALLE ASIENTO
# ==========================================================
class DetalleAsiento(models.Model):
    asiento = models.ForeignKey(
        CabeceraAsiento, 
        on_delete=models.CASCADE, 
        related_name="detalles"
    )
    cuenta = models.ForeignKey(
        Cuenta, 
        on_delete=models.PROTECT
    )
    auxiliar = models.ForeignKey(
        Auxiliar, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True
    )

    # Precisión contable: 15 dígitos con 2 decimales
    debe = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    haber = models.DecimalField(max_digits=15, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.cuenta.codigo} | D:{self.debe} H:{self.haber}"