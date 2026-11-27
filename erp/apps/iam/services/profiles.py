"""Profils (rôles) : statut, suppression, copie des droits."""
from django.db import transaction

from apps.audit.services import emit
from apps.core.errors import BusinessError
from apps.iam.models import Profile
from apps.iam.services.privileges import invalidate, profile_tree, save_profile_tree


@transaction.atomic
def save_profile(p: Profile, is_new):
    p.name = (p.name or "").strip().upper()
    if Profile.objects.filter(company=p.company, name=p.name).exclude(pk=p.pk).exists():
        raise BusinessError("CODE_EXISTS", field="name")
    p.save()
    invalidate(p.company_id)
    emit("ADMIN", "profils", "create" if is_new else "edit", obj=p, label=f"Profil {p.name}")
    return p


def deactivate(p, note="", actor=None):
    if p.status != Profile.ACTIVE:
        raise BusinessError("STATUS_INCOMPATIBLE")
    if p.name == "ADMINISTRATEUR":
        raise BusinessError("SELF_LOCKOUT")
    p.status = Profile.INACTIVE
    p.save(update_fields=["status"])
    invalidate(p.company_id)
    emit("ADMIN", "profils", "deactivate", obj=p, label=f"Profil désactivé · {p.name}", security=True)


def reactivate(p, note="", actor=None):
    if p.status != Profile.INACTIVE:
        raise BusinessError("STATUS_INCOMPATIBLE")
    p.status = Profile.ACTIVE
    p.save(update_fields=["status"])
    invalidate(p.company_id)
    emit("ADMIN", "profils", "reactivate", obj=p, label=f"Profil réactivé · {p.name}", security=True)


def deletable(p):
    n = p.users.count()
    if n:
        return False, f"Profil attribué à {n} utilisateur(s) : désactivez-le plutôt"
    return True, ""


def delete_profile(p):
    n = p.users.count()
    if n:
        raise BusinessError("PROFILE_IN_USE", n=n)
    emit("ADMIN", "profils", "delete", obj=p, label=f"Profil supprimé · {p.name}")
    p.module_grants.all().delete()
    p.function_grants.all().delete()
    p.privilege_grants.all().delete()
    p.soft_delete()


def copy_from(target, source, actor):
    return save_profile_tree(target, profile_tree(source), actor)
