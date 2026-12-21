"""Synchronisation idempotente du catalogue (modules → fonctions → privilèges)
depuis un manifeste. Les fonctions/privilèges retirés passent is_active=False
(les droits sont conservés pour l'audit mais ignorés à l'évaluation)."""
from apps.tenancy import db as transaction
from apps.core.module_names import module_label

from apps.iam.models import FunctionCatalog, ModuleCatalog, PrivilegeCatalog, catalog_uuid
from apps.iam.services.privileges import invalidate

ORDER = {"ADMIN": 0, "ACCOUNTING": 1, "HRPAYROLL": 2, "BUSINESS": 3, "BOOKING": 4}


@transaction.atomic
def sync_catalog(manifest):
    code = manifest["code"]
    mod, _ = ModuleCatalog.objects.update_or_create(
        id=catalog_uuid(code), defaults={"code": code, "name": module_label(code, manifest["name"]), "sort_order": ORDER.get(code, 9)})
    keep_f = set()
    for i, f in enumerate(manifest.get("functions", [])):
        fn, _ = FunctionCatalog.objects.update_or_create(
            id=catalog_uuid(code, f["code"]),
            defaults={"module_code": code, "code": f["code"], "label": f["label"], "menu_path": f.get("menu", ""),
                      "sort_order": i, "is_active": True})
        keep_f.add(fn.pk)
        keep_p = set()
        for j, p in enumerate(f.get("privileges", [])):
            pv, _ = PrivilegeCatalog.objects.update_or_create(
                id=catalog_uuid(code, f["code"], p["code"]),
                defaults={"function": fn, "code": p["code"], "label": p["label"],
                          "is_read": bool(p.get("is_read")), "sort_order": j, "is_active": True})
            keep_p.add(pv.pk)
        for pv in PrivilegeCatalog.objects.filter(function=fn, is_active=True).exclude(pk__in=keep_p):
            pv.is_active = False
            pv.save(update_fields=["is_active", "updated_at"])
    for fn in FunctionCatalog.objects.filter(module_code=code, is_active=True).exclude(pk__in=keep_f):
        fn.is_active = False
        fn.save(update_fields=["is_active", "updated_at"])
    invalidate(None)
    return mod


@transaction.atomic
def disable_module_catalog(code):
    for fn in FunctionCatalog.objects.filter(module_code=code, is_active=True):
        fn.is_active = False
        fn.save(update_fields=["is_active", "updated_at"])
