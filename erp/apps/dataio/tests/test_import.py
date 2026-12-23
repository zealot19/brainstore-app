"""Moteur d'import : en-têtes, validation, modes, rapport, export."""
from django.core.files.uploadedfile import SimpleUploadedFile

from apps.core.models import Branch
from apps.dataio.models import ImportJob, ImportRoutine
from conftest import H

CSV = ("Sigle;Nom;Pays;Ville;Telephone;Email;Adresse\n"
       "kri;Kribi;cm;Kribi;;kri@x.cm;Port\n"
       "EBO;;CM;Ebolowa;;;\n"
       "LIM;Limbé;CM;Limbé;;pas-un-email;\n").encode("cp1252")


def test_import_valid_only_and_report(admin_client):
    r = ImportRoutine.objects.get(label="Importer les agences")
    resp = admin_client.post(f"/securite/import-export/{r.pk}/importer/", {"file": SimpleUploadedFile("a.csv", CSV)}, **H)
    assert resp.status_code == 200
    job = ImportJob.objects.get()
    # The preview runs the import's own checks: missing name and invalid e-mail (QA DEF-23).
    assert job.status == "VALIDATED" and job.rows_total == 3 and job.rows_error == 2 and job.rows_ok == 1
    resp = admin_client.post(f"/securite/import-export/import/{job.pk}/", {"mode": "VALID_ONLY"}, **H)
    job.refresh_from_db()
    assert job.status == "DONE" and job.rows_ok == 1 and job.rows_error == 2  # nom manquant + e-mail invalide
    assert Branch.objects.get(code="KRI").country_code == "CM"
    assert "Ebolowa" in job.report
    assert admin_client.get(f"/securite/import-export/import/{job.pk}/rapport.csv").status_code == 200


def test_import_all_or_nothing(admin_client):
    r = ImportRoutine.objects.get(label="Importer les agences")
    admin_client.post(f"/securite/import-export/{r.pk}/importer/", {"file": SimpleUploadedFile("a.csv", CSV)}, **H)
    job = ImportJob.objects.get()
    admin_client.post(f"/securite/import-export/import/{job.pk}/", {"mode": "ALL_OR_NOTHING"}, **H)
    job.refresh_from_db()
    assert job.status == "FAILED" and not Branch.objects.filter(code="KRI").exists()


def test_header_mismatch(admin_client):
    r = ImportRoutine.objects.get(label="Importer les agences")
    admin_client.post(f"/securite/import-export/{r.pk}/importer/", {"file": SimpleUploadedFile("a.csv", b"Foo,Bar\n1,2\n")}, **H)
    job = ImportJob.objects.get()
    assert job.status == "FAILED" and "En-têtes" in job.preview["errors"][0]["message"]


def test_export_and_template(admin_client):
    r = ImportRoutine.objects.get(label="Importer les agences")
    resp = admin_client.get(f"/securite/import-export/{r.pk}/export.csv")
    assert resp.status_code == 200 and "SIEGE" in resp.content.decode("utf-8-sig")
    resp = admin_client.get(f"/securite/import-export/{r.pk}/modele.csv")
    assert resp.content.decode("utf-8-sig").startswith("Sigle;Nom")


def test_contact_preview_matches_import_result(admin_client):
    """QA DEF-23: 2 good rows, no name, bad e-mail, unknown scope -> preview and import both 2 / 3."""
    from apps.dataio.models import ImportRoutineField
    from apps.espace.models import Contact
    from apps.core.models import Company
    routine = ImportRoutine.objects.create(company=Company.objects.get(), module_code="ADMIN", main_table="ws_contact",
                                           label="QA contacts", headers="Nom;Email;Portee")
    for column, field in (("Nom", "last_name"), ("Email", "work_email"), ("Portee", "scope")):
        ImportRoutineField.objects.create(routine=routine, source_column=column, target_field=field)
    data = ("Nom;Email;Portee\nAlpha;alpha@x.cm;PRIVATE\nBeta;beta@x.cm;PUBLIC\n;sans@nom.cm;PRIVATE\n"
            "Gamma;pas-un-mail;PRIVATE\nDelta;delta@x.cm;SECRET\n").encode()
    admin_client.post(f"/securite/import-export/{routine.pk}/importer/", {"file": SimpleUploadedFile("c.csv", data)}, **H)
    job = ImportJob.objects.get(routine=routine)
    assert (job.rows_ok, job.rows_error) == (2, 3)
    admin_client.post(f"/securite/import-export/import/{job.pk}/", {"mode": "VALID_ONLY"}, **H)
    job.refresh_from_db()
    assert (job.rows_ok, job.rows_error) == (2, 3)
    assert sorted(Contact.objects.filter(last_name__in=["ALPHA", "BETA", "GAMMA", "DELTA"]).values_list("last_name", flat=True)) == ["ALPHA", "BETA"]
