from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from tasks.models import Task

class Command(BaseCommand):
    help = "Crea datos de ejemplo alineados a Besimplit (combustible, producción, mantenciones, bodega y costos)."

    def handle(self, *args, **options):
        Task.objects.all().delete()

        now = timezone.now()
        samples = [
            # Combustible
            {
                "title": "Conciliar consumo de combustible - Faena Norte",
                "description": "Cruzar litros cargados vs. telemetría. Detectar desvíos > 5%.",
                "completed": False, "days_ago": 0
            },
            {
                "title": "Configurar alertas de sobreconsumo",
                "description": "Umbral por equipo y turno. Notificar a jefatura por email.",
                "completed": True, "days_ago": 2
            },

            # Producción
            {
                "title": "Cargar producción diaria (m³) Zona 3",
                "description": "Validar contra guía de despacho. Adjuntar respaldo.",
                "completed": False, "days_ago": 1
            },

            # Mantenciones
            {
                "title": "Plan de mantención preventiva semana 44",
                "description": "Backlog crítico: correas + lubricación. Coordinar con jefe de taller.",
                "completed": True, "days_ago": 5
            },
            {
                "title": "Registrar OT finalizadas",
                "description": "Cerrar 7 OT y actualizar costos asociados (rep. y HH).",
                "completed": False, "days_ago": 3
            },

            # Bodega
            {
                "title": "Inventario cíclico de repuestos",
                "description": "Contar top 20 SKUs con mayor rotación. Ajustar stock si aplica.",
                "completed": False, "days_ago": 6
            },

            # Costos
            {
                "title": "Reporte semanal de costos por frente",
                "description": "Combustible, mantenciones y HH por centro de costo.",
                "completed": True, "days_ago": 7
            },

            {
                "title": "Analizar variaciones de costos mes actual",
                "description": "Identificar desviaciones > 10% vs. presupuesto. Preparar presentación.",
                "completed": False, "days_ago": 4
            },
        ]

        created = 0
        for s in samples:
            created_at = (timezone.now() - timedelta(days=s.pop("days_ago")))
            Task.objects.create(created_at=created_at, **s)
            created += 1

        self.stdout.write(self.style.SUCCESS(f"✔ Seed creado: {created} tareas alineadas al negocio."))
