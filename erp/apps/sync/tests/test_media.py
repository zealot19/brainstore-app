"""Incoming media must remain inside the configured media directory."""
import base64

import pytest
from django.core.exceptions import ValidationError

from apps.sync.apply import _write_media


def payload(name):
    return {"__media__": {"file": {"name": name, "b64": base64.b64encode(b"image").decode()}}}


@pytest.mark.parametrize("name", ["../escaped.txt", "absolute"])
def test_media_rejects_paths_outside_root(settings, tmp_path, name):
    settings.MEDIA_ROOT = tmp_path / "media"
    if name == "absolute":
        name = str(tmp_path / "escaped.txt")
    with pytest.raises(ValidationError):
        _write_media(payload(name))
    assert not (tmp_path / "escaped.txt").exists()


def test_media_rejects_symlink_escape(settings, tmp_path):
    root = tmp_path / "media"
    root.mkdir()
    outside = tmp_path / "outside"
    outside.mkdir()
    (root / "link").symlink_to(outside, target_is_directory=True)
    settings.MEDIA_ROOT = root
    with pytest.raises(ValidationError):
        _write_media(payload("link/file.txt"))
    assert not (outside / "file.txt").exists()


def test_media_creates_valid_relative_file_without_overwrite(settings, tmp_path):
    settings.MEDIA_ROOT = tmp_path / "media"
    _write_media(payload("logos/company.png"))
    file = settings.MEDIA_ROOT / "logos/company.png"
    assert file.read_bytes() == b"image"
    file.write_bytes(b"existing")
    _write_media(payload("logos/company.png"))
    assert file.read_bytes() == b"existing"
