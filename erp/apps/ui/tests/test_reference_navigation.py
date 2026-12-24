from types import SimpleNamespace


def test_adopted_features_are_discoverable_in_navigation():
    from apps.ui.registry import BY_ID
    ids={'conf-imprimantes','conf-impression','bk-imprimantes','bk-plages','bk-typesvoyage',
         'bk-reglesfidelite','bk-flotte-types-documents','bk-flotte-types-personnels','bk-denominations','bk-value-types','bk-payment-methods',
         'bk-refund-policies','bk-treasury-settings','bk-planification-caisse','bk-remboursements',
         'bk-domicile','bk-rapports','bk-annuel','platform-institutions','platform-packages'}
    assert ids<=BY_ID.keys(),ids-BY_ID.keys()
    for name in ids:
        assert BY_ID[name].url.startswith('/')


def test_workstation_navigation_and_platform_authority_are_separate(monkeypatch):
    from apps.ui import registry
    monkeypatch.setattr(registry,'module_installed',lambda user,code:True)
    clerk=SimpleNamespace(is_authenticated=True,is_platform_operator=False,
        has_priv=lambda code:code=='BOOKING.vente.sell')
    assert registry.BY_ID['bk-imprimantes'].allowed(clerk)
    assert not registry.BY_ID['conf-impression'].allowed(clerk)
    company_admin=SimpleNamespace(is_authenticated=True,is_superuser=True,is_platform_operator=False,has_priv=lambda _:True)
    assert not registry.BY_ID['platform-institutions'].allowed(company_admin)
    company_admin.is_platform_operator=True
    assert registry.BY_ID['platform-institutions'].allowed(company_admin)


def test_transvia_configuration_hides_unused_fleet_catalogues():
    from apps.ui.registry import BY_ID
    for hidden in ('bk-flotte-marques', 'bk-flotte-modeles', 'bk-flotte-categories', 'bk-flotte-carburants',
                   'bk-flotte-transmissions', 'bk-flotte-tractions', 'bk-flotte-etiquettes', 'bk-flotte-parkings',
                   'bk-flotte-parametres', 'bk-flotte-interventions', 'bk-flotte-types-interventions', 'bk-natures'):
        assert hidden not in BY_ID
