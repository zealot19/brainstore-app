"""Stage only server components from the digest-verified official Windows archive."""
import argparse
from pathlib import Path, PurePosixPath
import shutil
import stat
from zipfile import ZipFile

DIRECTORIES={"bin","lib","share","doc"}
REQUIRED={"bin/postgres.exe","bin/pg_ctl.exe","bin/initdb.exe","bin/pg_dump.exe"}


def stage(archive_path,destination):
    destination=Path(destination)
    if destination.exists():raise FileExistsError("Database payload destination already exists")
    with ZipFile(archive_path) as archive:
        selected=[]
        for member in archive.infolist():
            path=PurePosixPath(member.filename)
            if (path.is_absolute() or ".." in path.parts or "\\" in member.filename
                    or any(":" in part for part in path.parts)
                    or stat.S_ISLNK(member.external_attr >> 16)):
                raise ValueError("Unsafe PostgreSQL archive path")
            if not path.parts or path.parts[0]!="pgsql":continue
            relative=PurePosixPath(*path.parts[1:])
            if not relative.parts:continue
            root=relative.parts[0]
            legal=len(relative.parts)==1 and root.upper().startswith(("LICENSE","COPYRIGHT"))
            if root in DIRECTORIES or legal:selected.append((member,relative))
        files={str(path) for member,path in selected if not member.is_dir()}
        if not REQUIRED.issubset(files):raise ValueError("Incomplete PostgreSQL server archive")
        if not any(name.startswith("lib/") for name in files) or not any(name.startswith("share/") for name in files):
            raise ValueError("PostgreSQL server libraries/catalogues required")
        destination.mkdir(parents=True)
        for member,relative in selected:
            target=destination.joinpath(*relative.parts)
            if member.is_dir():target.mkdir(parents=True,exist_ok=True);continue
            target.parent.mkdir(parents=True,exist_ok=True)
            with archive.open(member) as source,target.open("xb") as output:shutil.copyfileobj(source,output)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("archive",type=Path)
    parser.add_argument("destination",type=Path)
    arguments=parser.parse_args()
    stage(arguments.archive,arguments.destination)
