"""Validate and package only the blank QA handoff, never application data."""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from validate import main as validate

ROOT=Path(__file__).resolve().parent.parent


def main():
 validate()
 files=sorted(path for path in ROOT.rglob('*') if path.is_file() and '__pycache__' not in path.parts and path.suffix in {'.md','.html','.csv','.json','.py'} and path.name!='PACKAGE-MANIFEST.json')
 manifest={'purpose':'Unexecuted full-platform QA handoff','application_baseline':'79cd20b','files':[{'path':str(path.relative_to(ROOT)),'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()} for path in files]}
 manifest_path=ROOT/'PACKAGE-MANIFEST.json';manifest_path.write_text(json.dumps(manifest,indent=2)+'\n')
 files=sorted([*files,manifest_path])
 target=ROOT.parent/'BrainStore-QA-Handoff-v1.0.zip'
 with ZipFile(target,'w',ZIP_DEFLATED) as archive:
  for path in files:archive.write(path,'BrainStore-QA-Handoff/'+str(path.relative_to(ROOT)))
 with ZipFile(target) as archive:
  assert archive.testzip() is None
  assert len(archive.namelist())==len(files)
  for path in files:assert archive.read('BrainStore-QA-Handoff/'+str(path.relative_to(ROOT)))==path.read_bytes()
 delivery={'file':target.name,'bytes':target.stat().st_size,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'files':len(files),'archive_integrity':'Every member matches the validated packet','platform_tests_executed':False,'all_result_rows_initially':'NOT_RUN'}
 (ROOT.parent/'QA-Handoff-delivery.json').write_text(json.dumps(delivery,indent=2)+'\n')
 print(json.dumps(delivery,indent=2))

if __name__=='__main__':main()
