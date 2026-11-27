"""Invalidation du cache des droits quand profils / droits / super-admin changent."""
from django.db.models.signals import m2m_changed, post_delete, post_save
from django.dispatch import receiver

from apps.iam.models import Profile, ProfileFunction, ProfileModule, ProfilePrivilege, User
from apps.iam.services.privileges import invalidate


@receiver(post_save, sender=Profile)
@receiver(post_save, sender=User)
def _profile_or_user_saved(sender, instance, **kwargs):
    invalidate(instance.company_id)


@receiver(post_save, sender=ProfileModule)
@receiver(post_save, sender=ProfileFunction)
@receiver(post_save, sender=ProfilePrivilege)
@receiver(post_delete, sender=ProfileModule)
@receiver(post_delete, sender=ProfileFunction)
@receiver(post_delete, sender=ProfilePrivilege)
def _grant_changed(sender, instance, **kwargs):
    company_id = Profile.all_objects.filter(pk=instance.profile_id).values_list("company_id", flat=True).first()
    invalidate(company_id)


@receiver(m2m_changed, sender=User.profiles.through)
def _user_profiles_changed(sender, instance, **kwargs):
    invalidate(getattr(instance, "company_id", None))
