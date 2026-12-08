"""Malformed import input must produce a failed job without crossing tenants."""
import io
import zipfile

import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from openpyxl import Workbook

from apps.core.errors import BusinessError
from apps.dataio.services import read_table
from apps.dataio.models import ImportJob, ImportRoutine
from conftest import H


def test_corrupt_workbook_upload_returns_validation_report(admin_client, seeded):
    routine = ImportRoutine.objects.filter(company=seeded, main_table="core_branch").first()
    response = admin_client.post(f"/securite/import-export/{routine.pk}/importer/", {
        "file": SimpleUploadedFile("broken.xlsx", b"not a workbook"),
    }, **H)
    assert response.status_code == 200
    job = ImportJob.objects.get(routine=routine)
    assert job.status == ImportJob.FAILED
    assert job.preview["errors"]


def test_structurally_corrupt_xlsx_reports_validation_error():
    original = io.BytesIO()
    workbook = Workbook()
    workbook.active.append(["Code"])
    workbook.save(original)
    workbook.close()
    corrupt = io.BytesIO()
    with zipfile.ZipFile(original) as source, zipfile.ZipFile(corrupt, "w") as target:
        for name in source.namelist():
            data = source.read(name)
            if name == "xl/styles.xml":
                data = (b'<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
                        b'<fonts count="1"><font><sz val="bad"/></font></fonts></styleSheet>')
            target.writestr(name, data)
    with pytest.raises(BusinessError):
        read_table(corrupt.getvalue(), "broken.xlsx")
