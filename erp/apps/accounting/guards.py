"""Application ORM guards for preserved posted evidence (not a substitute for DB access control)."""
from django.apps import apps
from django.db import models
from django.db.models import Q
from apps.core.models_base import LiveQuerySet
from apps.core.errors import BusinessError


def _posted_lines(qs):
    if qs.filter(Q(entry__status='VALIDATED')|Q(entry__fiscal_year__status='CLOSED')).exists():
        raise BusinessError('ENTRY_VALIDATED')


class EntryQuerySet(LiveQuerySet):
    def _guard(self):
        if self.filter(status='VALIDATED').exists():raise BusinessError('ENTRY_VALIDATED')

    def update(self,**kwargs):
        if 'status' in kwargs:raise BusinessError('ENTRY_VALIDATION_WORKFLOW')
        if set(kwargs)-{'updated_at','updated_by','updated_by_id','version'}:self._guard()
        return super().update(**kwargs)

    def delete(self):
        self._guard()
        return super().delete()

    def bulk_create(self,objs,**kwargs):
        objs=list(objs)
        if any(o.status=='VALIDATED' for o in objs):raise BusinessError('ENTRY_VALIDATED')
        if self.model.all_objects.filter(pk__in=[o.pk for o in objs if o.pk],status='VALIDATED').exists():raise BusinessError('ENTRY_VALIDATED')
        return super().bulk_create(objs,**kwargs)


class LineQuerySet(models.QuerySet):
    def update(self,**kwargs):
        if set(kwargs)&{'entry','entry_id'}:raise BusinessError('ENTRY_VALIDATED')
        _posted_lines(self)
        return super().update(**kwargs)

    def delete(self):
        _posted_lines(self)
        return super().delete()

    def bulk_create(self,objs,**kwargs):
        objs=list(objs)
        entry=apps.get_model('accounting','Entry')
        if entry.all_objects.filter(pk__in=[o.entry_id for o in objs]).filter(Q(status='VALIDATED')|Q(fiscal_year__status='CLOSED')).exists():
            raise BusinessError('ENTRY_VALIDATED')
        _posted_lines(self.model.objects.filter(pk__in=[o.pk for o in objs if o.pk]))
        return super().bulk_create(objs,**kwargs)
