"""Keep the database runtime while excluding bundled administrative applications."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile

STAGER=Path(__file__).parents[1]/"windows"/"stage_postgres.py"

class PostgresPayloadTests(unittest.TestCase):
    def stage(self):
        spec=importlib.util.spec_from_file_location("postgres_stager",STAGER)
        module=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module.stage

    def archive(self,path,extra=()):
        with ZipFile(path,"w") as archive:
            for name in ("bin/postgres.exe","bin/pg_ctl.exe","bin/initdb.exe","bin/pg_dump.exe",
                         "bin/libssl-3-x64.dll","lib/plpgsql.dll","share/postgres.bki",
                         "doc/postgresql/html/legalnotice.html",*extra):
                archive.writestr("pgsql/"+name,b"vendor-runtime")

    def test_stages_server_libraries_catalogues_and_legal_notice_without_pgadmin(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);archive=root/"postgres.zip";destination=root/"server"
            self.archive(archive,["pgAdmin 4/runtime/resources/app/node_modules/private.js",
                                  "pgAdmin 4/python/Lib/site-packages/certifi/cacert.pem"])
            self.stage()(archive,destination)
            self.assertEqual((destination/"bin/libssl-3-x64.dll").read_bytes(),b"vendor-runtime")
            self.assertTrue((destination/"lib/plpgsql.dll").is_file())
            self.assertTrue((destination/"share/postgres.bki").is_file())
            self.assertTrue((destination/"doc/postgresql/html/legalnotice.html").is_file())
            self.assertFalse((destination/"pgAdmin 4").exists())

    def test_rejects_archive_traversal_and_preserves_existing_destination(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);archive=root/"postgres.zip";destination=root/"server"
            self.archive(archive,["bin/../../outside.exe"])
            with self.assertRaises(ValueError):self.stage()(archive,destination)
            self.assertFalse(destination.exists())
            destination.mkdir();marker=destination/"keep";marker.write_text("keep")
            with self.assertRaises(FileExistsError):self.stage()(archive,destination)
            self.assertEqual(marker.read_text(),"keep")
