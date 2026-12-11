"""Fleet configuration editors registered alongside existing G-Booking screens."""
from django import forms
from apps.fleet import models as M
from apps.fleet.forms import FleetForm
from apps.transport.screens import BkScreen
from apps.ui.crud import Col


class CatalogScreen(BkScreen):
    menu = 't-conf'
    function = 'flotte-config'
    search_fields = ['code', 'label']
    columns = [Col('code', 'Code', 'code', sort='code'), Col('label', 'Libellé', sort='label'), Col('active', 'Actif')]

    def can_delete(self, obj):
        # Soft deletion must not invalidate references that remain in use.
        for rel in obj._meta.related_objects:
            if not rel.one_to_many and not rel.many_to_many:
                continue
            manager = getattr(obj, rel.get_accessor_name(), None)
            if manager is not None and manager.exists():
                return False, 'Cet élément est utilisé.'
        return True, ''


def editor(model, slug, title, fields):
    meta = type('Meta', (), {'model': model, 'fields': fields})
    form = type(model.__name__ + 'Form', (FleetForm,), {'Meta': meta, '__module__': __name__, 'ui': {}})
    cls = type(model.__name__ + 'Screen', (CatalogScreen,), {'id': 'bk-flotte-' + slug, 'title': title,
               'base': 'transport/configuration/flotte/' + slug, 'model': model, 'form_class': form, '__module__': __name__})
    if model == M.Intervention:
        cls.function = 'vehicules'
        cls.search_fields = ['vehicle__plate', 'description']
        cls.columns = [Col('vehicle', 'Véhicule'), Col('intervention_type', 'Intervention'), Col('started_on', 'Début', 'date'), Col('completed_on', 'Fin', 'date'), Col('cost', 'Coût', 'money')]
    elif model == M.FleetSettings:
        cls.search_fields = []
        cls.default_order = ['pk']
        cls.columns = [Col('document_warning_days', "Alerte avant expiration (jours)")]
        def clean(self):
            data = super(form, self).clean()
            if M.FleetSettings.objects.filter(company=self.company).exclude(pk=self.instance.pk).exists():
                self.add_error(None, 'Un paramétrage existe déjà pour cette société.')
            return data
        form.clean = clean
    globals()[form.__name__] = form
    globals()[cls.__name__] = cls
    return cls()


BASE = ['code', 'label', 'active']
SCREENS = [
    editor(M.VehicleBrand, 'marques', 'Marques', BASE + ['country_of_origin']),
    editor(M.VehicleModel, 'modeles', 'Modèles de véhicules', BASE + ['brand', 'fuel_type', 'transmission', 'traction', 'seats', 'doors', 'horsepower', 'payload_kg']),
    editor(M.VehicleCategory, 'categories', 'Catégories de véhicules', BASE),
    editor(M.FuelType, 'carburants', 'Carburants', BASE),
    editor(M.TransmissionType, 'transmissions', 'Transmissions', BASE),
    editor(M.TractionType, 'tractions', 'Tractions', BASE),
    editor(M.VehicleTag, 'etiquettes', 'Étiquettes de véhicules', BASE + ['color']),
    editor(M.DocumentType, 'types-documents', 'Types de documents', BASE + ['mandatory', 'requires_expiration']),
    editor(M.InterventionType, 'types-interventions', "Types d'interventions", BASE + ['category', 'interval_km', 'interval_days']),
    editor(M.ParkingLocation, 'parkings', 'Parkings', BASE + ['branch', 'location', 'notes']),
    editor(M.CrewType, 'types-personnels', 'Types de personnels', BASE + ['is_driver']),
    editor(M.FleetSettings, 'parametres', 'Alertes de la flotte', ['document_warning_days']),
    editor(M.Intervention, 'interventions', 'Interventions', ['vehicle', 'intervention_type', 'started_on', 'completed_on', 'odometer_km', 'cost', 'description']),
]
