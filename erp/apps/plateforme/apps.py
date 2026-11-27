from django.apps import AppConfig


class PlateformeConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.plateforme"
    verbose_name = "Plateforme (modules, licences, sauvegardes, maintenance)"
