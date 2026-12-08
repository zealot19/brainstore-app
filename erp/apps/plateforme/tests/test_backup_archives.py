from pathlib import Path
from unittest.mock import patch

from django.utils import timezone
from django.core.files.uploadedfile import SimpleUploadedFile

from apps.plateforme.services.backups import run_backup, import_backup


def test_same_second_backups_keep_independent_archives(seeded):
    instant = timezone.now()
    with patch('apps.plateforme.services.backups.timezone.localtime', return_value=instant):
        first = run_backup(seeded, 'ADMIN')
        assert first.status == 'DONE'
        original = Path(first.file_path).read_bytes()
        second = run_backup(seeded, 'ADMIN', origin='PRE_RESTORE')
    assert second.status == 'DONE'
    assert first.file_path != second.file_path
    assert Path(first.file_path).read_bytes() == original


def test_same_second_imports_keep_independent_files(seeded):
    source = run_backup(seeded, 'ADMIN')
    data = Path(source.file_path).read_bytes()
    with patch('apps.plateforme.services.backups.timezone.localtime', return_value=timezone.now()):
        first = import_backup(seeded, SimpleUploadedFile('a.bsk', data))
        second = import_backup(seeded, SimpleUploadedFile('b.bsk', data))
    assert first.file_path != second.file_path
