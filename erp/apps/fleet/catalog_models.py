"""Company-owned fleet reference data; legacy vehicle identifiers remain supported."""
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from apps.core.models_base import BaseModel


class ScopedFleetModel(BaseModel):
    class Meta:
        abstract = True

    def clean(self):
        super().clean()
        errors = {}
        for field in self._meta.fields:
            if isinstance(field, models.ForeignKey) and field.name != 'company' and getattr(self, field.attname):
                obj = getattr(self, field.name)
                if hasattr(obj, 'company_id') and self.company_id and obj.company_id != self.company_id:
                    errors[field.name] = 'Cet élément appartient à une autre société.'
                elif getattr(obj, 'is_deleted', False):
                    errors[field.name] = 'Cet élément a été supprimé.'
        if errors:
            raise ValidationError(errors)


class Catalog(ScopedFleetModel):
    code = models.CharField('Code', max_length=30)
    label = models.CharField('Libellé', max_length=160)
    active = models.BooleanField('Actif', default=True)

    class Meta:
        abstract = True
        ordering = ['code']
        constraints = [models.UniqueConstraint(fields=['company', 'code'], condition=models.Q(is_deleted=False), name='%(app_label)s_%(class)s_code')]

    def __str__(self):
        return self.label


class VehicleBrand(Catalog):
    country_of_origin = models.CharField("Pays d'origine", max_length=100, blank=True)


class VehicleCategory(Catalog):
    pass


class FuelType(Catalog):
    pass


class TransmissionType(Catalog):
    pass


class TractionType(Catalog):
    pass


class VehicleTag(Catalog):
    color = models.CharField('Couleur', max_length=30, blank=True)


class ParkingLocation(Catalog):
    branch = models.ForeignKey('core.Branch', verbose_name='Agence', null=True, blank=True, on_delete=models.PROTECT)
    location = models.CharField('Emplacement', max_length=255, blank=True)
    notes = models.TextField('Notes', blank=True)


class VehicleModel(Catalog):
    brand = models.ForeignKey(VehicleBrand, verbose_name='Marque', on_delete=models.PROTECT)
    fuel_type = models.ForeignKey(FuelType, verbose_name='Carburant', null=True, blank=True, on_delete=models.PROTECT)
    transmission = models.ForeignKey(TransmissionType, verbose_name='Transmission', null=True, blank=True, on_delete=models.PROTECT)
    traction = models.ForeignKey(TractionType, verbose_name='Traction', null=True, blank=True, on_delete=models.PROTECT)
    seats = models.PositiveSmallIntegerField('Places', null=True, blank=True)
    doors = models.PositiveSmallIntegerField('Portes', null=True, blank=True)
    horsepower = models.PositiveSmallIntegerField('Puissance (ch)', null=True, blank=True)
    payload_kg = models.PositiveIntegerField('Charge utile (kg)', null=True, blank=True)


class DocumentType(Catalog):
    mandatory = models.BooleanField('Obligatoire au départ', default=False)
    requires_expiration = models.BooleanField('Expiration requise', default=True)


class InterventionType(Catalog):
    category = models.CharField('Catégorie', max_length=10, choices=[('SERVICE', 'Entretien'), ('CONTRACT', 'Contrat'), ('BOTH', 'Les deux')], default='BOTH')
    interval_km = models.PositiveIntegerField('Intervalle (km)', null=True, blank=True)
    interval_days = models.PositiveIntegerField('Intervalle (jours)', null=True, blank=True)


class CrewType(Catalog):
    is_driver = models.BooleanField('Chauffeur', default=False)

    def clean(self):
        super().clean()
        if self.is_driver and self.pk and self.members.filter(licence_number='').exists():
            raise ValidationError({'is_driver': 'Renseignez les permis des personnels avant de classer ce type comme chauffeur.'})

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.is_driver:
            self.members.update(role='DRIVER')
        else:
            self.members.filter(role='DRIVER').update(role='ATTENDANT')


class FleetSettings(ScopedFleetModel):
    document_warning_days = models.PositiveSmallIntegerField("Alerte avant expiration (jours)", default=30)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['company'], condition=models.Q(is_deleted=False), name='fleet_settings_company')]

    def __str__(self):
        return f'Alerte documents : {self.document_warning_days} jours'


def warning_days(company_id):
    value = FleetSettings.objects.filter(company_id=company_id).values_list('document_warning_days', flat=True).first()
    return 30 if value is None else value


class Intervention(ScopedFleetModel):
    vehicle = models.ForeignKey('fleet.Vehicle', verbose_name='Véhicule', on_delete=models.PROTECT, related_name='interventions')
    intervention_type = models.ForeignKey(InterventionType, verbose_name="Type d'intervention", on_delete=models.PROTECT)
    started_on = models.DateField('Début')
    completed_on = models.DateField('Fin', null=True, blank=True)
    odometer_km = models.PositiveIntegerField('Kilométrage', null=True, blank=True)
    cost = models.DecimalField('Coût', max_digits=18, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    description = models.TextField('Description', blank=True)

    class Meta:
        ordering = ['-started_on']

    def clean(self):
        super().clean()
        if self.started_on and self.completed_on and self.completed_on < self.started_on:
            raise ValidationError({'completed_on': 'La fin ne peut précéder le début.'})

    def __str__(self):
        return f'{self.vehicle} · {self.intervention_type}'
