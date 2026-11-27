from django.apps import AppConfig


class IamConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.iam"
    verbose_name = "Identités et accès"

    def ready(self):
        from apps.iam import signals  # noqa: F401
