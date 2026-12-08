"""Langues : interface selon l'utilisateur (sélecteur), documents imprimés selon le Paramétrage."""
import pytest

from apps.core.models import CompanySettings
from apps.ui import i18n


@pytest.fixture
def admin_user(seeded):
    from apps.iam.models import User
    return User.objects.get(username="admin")


def en():
    return i18n.catalog("en")


def test_exact_pattern_and_dates():
    t = en()
    assert t("Enregistrer") == "Save"
    assert t("  Annuler\n") == "  Cancel\n"  # espaces de bord conservés
    assert t("{0} écriture(s)".replace("{0}", "12")) == "12 entry(ies)"
    assert t("Supprimer « Nouveau colis » ?") == "Delete “New parcel”?"  # le contenu cité est traduit s'il est connu
    assert t("Supprimer « ABENA Odette » ?") == "Delete “ABENA Odette”?"
    assert t("Bilan au 31 décembre 2026") == "Balance sheet at December 31, 2026"
    assert t("ABENA Odette") == "ABENA Odette"  # donnée inconnue : inchangée


def test_html_zones():
    """Zone de document : écran dans la langue de l'interface, copie d'impression dans la langue des documents."""
    html = ('<h1 title="Imprimer">Factures</h1><script>const x="Factures"</script>'
            '<div class="paper" id="p1"><b>Facture</b><p>Net à payer</p></div><p>Net à payer</p><textarea>Facture</textarea>')
    out = i18n.translate_html(html, en(), None)  # interface en anglais, documents en français
    assert '<h1 title="Print">Invoices</h1>' in out
    assert 'const x="Factures"' in out and "<textarea>Facture</textarea>" in out
    assert '<div class="i18n-scr paper" id="p1"><b>Invoice</b><p>Net pay</p></div>' in out
    assert '<div class="i18n-prt paper"><b>Facture</b><p>Net à payer</p></div><p>Net pay</p>' in out  # sans id dupliqué
    out = i18n.translate_html(html, None, en())  # interface en français, documents en anglais
    assert '<div class="i18n-scr paper" id="p1"><b>Facture</b>' in out and '<div class="i18n-prt paper"><b>Invoice</b>' in out
    same = i18n.translate_html(html, en(), en())  # même langue : une seule copie
    assert "i18n-prt" not in same and '<div class="paper" id="p1"><b>Invoice</b>' in same


def test_working_zone_with_fields_follows_interface():
    html = '<div class="paper"><label>Facture</label><input name="q"></div>'
    out = i18n.translate_html(html, en(), None)
    assert out == '<div class="paper"><label>Invoice</label><input name="q"></div>'


def test_switch_language_persists_on_user(admin_client, admin_user):
    r = admin_client.post("/ui/langue/", {"lang": "en", "next": "/"})
    assert r.status_code == 302
    admin_user.refresh_from_db()
    assert admin_user.language == "en-GB"
    body = admin_client.get("/", follow=True).content.decode()
    assert '<html lang="en">' in body and "Change theme" in body and "/ui/i18n/en.js" in body
    admin_client.post("/ui/langue/", {"lang": "fr", "next": "https://evil.example/"})
    admin_user.refresh_from_db()
    assert admin_user.language == "fr-FR"


def test_documents_follow_company_language(admin_client, admin_user):
    s = CompanySettings.objects.first()
    s.default_language = "en-GB"
    s.save()
    body = admin_client.get("/", follow=True).content.decode()  # interface toujours en français
    assert '<html lang="fr">' in body and "Changer de thème" in body and "i18n/en.js" not in body


def test_i18n_js_catalog(db, client):
    r = client.get("/ui/i18n/en.js")
    assert r.status_code == 200 and b"window.BS_I18N=" in r.content and "Save".encode() in r.content


def test_language_chosen_on_login_page_is_kept(seeded, client):
    from apps.iam.models import User
    client.post("/ui/langue/", {"lang": "en", "next": "/connexion/"})
    assert "Sign in" in client.get("/connexion/").content.decode()
    client.post("/connexion/", {"username": "admin", "password": "Brainstore@2026"})
    assert User.objects.get(username="admin").language == "en-GB"
    assert "/ui/i18n/en.js" in client.get("/", follow=True).content.decode()


def test_separator_phrases_translate_piecewise():
    t = en()
    assert t("0 départ(s) aujourd'hui · 0 voyageur(s) · 0 colis en transit.") == \
        "0 departure(s) today · 0 passenger(s) · 0 parcel(s) in transit."
    assert t("Recette et voyageurs · 14 jours") == "Revenue and passengers · 14 days"


# ─── Audit de traduction anglaise (28/11/2026) ──────────────────────────────
@pytest.mark.parametrize("fr, ctx, en", [
    ("EUR", (), "EUR"),                                   # B21 : décalage de ligne du catalogue (EUR → HEADER)
    ("ENTETE", (), "HEADER"),                             # A07
    ("Actif", ("rep-bilan",), "Assets"),                  # C12 : sens comptable dans le bilan…
    ("Actif", (), "Active"),                              # … statut ailleurs
    ("Mar", ("week",), "Tue"),                            # A16
    ("lun., mar., ven.", (), "Mon, Tue, Fri"),            # jours de planification
    ("Bon de commande", ("sale",), "Sales order"),        # B13
    ("Bon de commande", (), "Purchase order"),
    ("Pièce", ("unit",), "Piece"),
    ("Net à payer", ("m-business",), "Amount payable"),
    ("Clôturée", ("m-booking",), "Settled"),              # sessions : Fermée ≠ Clôturée
    ("Soldes", (), "Clearance sale"),                     # B07
    ("Équilibrer", (), "Balance entry"),                  # C13
    ("Montant (page)", (), "Amount (page)"),              # X07
    ("Reste dû (page)", (), "Amount due (page)"),
    ("Agence : tous", (), "Branch: All"),                 # X04
    ("Édité le 28 nov. 2026 par admin", (), "Printed on 28 Nov 2026 by admin"),  # X05
    ("du 01 nov. 2026 au 28 nov. 2026", (), "from 1 Nov 2026 to 28 Nov 2026"),   # X06
    ("Billet de 10 000", (), "10,000 banknote"),
    ("Pièce de 500", (), "500 coin"),
    ("Fond", (), "Opening float"),
    ("50 000 XAF", (), "50,000 XAF"),                     # X08 : format numérique anglais
    ("4,2 %", (), "4.2%"),
    ("Prime d'ancienneté", (), "Seniority bonus"),        # H07 : données de référence semées
    ("Contrat à durée déterminée", (), "Fixed-term contract"),
    ("Réserve légale", (), "Legal reserve"),
    ("HT 0 · TVA 0", (), "Excl. tax 0 · VAT 0"),           # B17
    ("Droit 30 j · pris 0 j", (), "Entitlement 30 days · taken 0 days"),  # H14
])
def test_audit_cases(fr, ctx, en):
    assert en_t()(fr, ctx) == en


def en_t():
    return i18n.catalog("en")


def test_identifiers_and_codes_untouched():
    t = en_t()
    for s in ("SESS002/26", "28/11/2026", "09:12", "INV-0001/26", "BQ-%n/%y", "{utilisateur}"):
        assert t(s) == s


def test_sms_bodies_not_translated():
    """Les SMS partent dans la langue de leur modèle : l'interface anglaise ne doit pas faire croire l'inverse."""
    t = en_t()
    s = "Bonjour Paul, votre colis C1 est disponible à l'agence de Douala. Munissez-vous de votre CNI."
    assert t(s) == s


@pytest.mark.parametrize("count,warning", [
    (1, "1 employee is missing a CNPS number. Complete it before filing."),
    (2, "2 employees are missing CNPS numbers. Complete them before filing."),
])
def test_dipe_warning_translates_with_employer_number(count, warning):
    source = (f"{count} salarié(s) sans n° CNPS : à compléter avant dépôt. "
              "Employeur CNPS 1234567 · source : bulletins clôturés ou validés.")
    translated = en_t()(source)
    assert translated.startswith(warning + " Employer CNPS no. 1234567")
    assert "salarié" not in translated and "bulletins clôturés" not in translated


def test_translate_no_keeps_codes():
    out = i18n.translate_html('<td><span translate="no">mois</span></td><td>Mois</td>', en_t(), None)
    assert '<span translate="no">mois</span>' in out and "<td>Month</td>" in out


def test_balance_sheet_assets_label(admin_client):
    from tests_support.accounting import setup_accounting
    setup_accounting(CompanySettings.objects.first().company)
    CompanySettings.objects.update(default_language="en-GB")  # langue des documents
    r = admin_client.get("/comptabilite/etats/bilan/?go=1")
    body = r.content.decode()
    assert r.status_code == 200, body[:300]
    paper = body[body.index('data-ctx="rep-bilan"'):]
    assert "Assets" in paper and ">Active<" not in paper
