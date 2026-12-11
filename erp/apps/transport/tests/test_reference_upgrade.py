import pytest
from packaging.version import Version
from apps.transport.manifest import MANIFEST
from apps.iam.models import Profile
from apps.iam.services.privileges import profile_tree, tree_codes
from apps.plateforme.services.catalogue import sync_catalog
from apps.plateforme.services.modules import _seed_from_manifest


@pytest.mark.django_db
def test_reference_upgrade_grants_new_rights_only_to_administrator(seeded):
    assert Version(MANIFEST['version']) > Version('3.0.0')
    ordinary=Profile.objects.create(company=seeded,name='QA ordinary')
    sync_catalog(MANIFEST)
    _seed_from_manifest(seeded,MANIFEST)
    codes=tree_codes(profile_tree(Profile.objects.get(company=seeded,name='ADMINISTRATEUR')))
    assert {'BOOKING.flotte-config.read','BOOKING.plages.read','BOOKING.typesvoyage.read','BOOKING.reglesfidelite.read'} <= codes
    assert not tree_codes(profile_tree(ordinary))
