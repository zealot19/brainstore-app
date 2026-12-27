Unicode True
!include "MUI2.nsh"
Name "BrainStore Agency Cleanup"
OutFile "BrainStore-Agency-Cleanup.exe"
RequestExecutionLevel admin
ShowInstDetails show
!define MUI_INSTFILESPAGE_FINISHHEADER_TEXT "Cleanup finished"
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_LANGUAGE "English"

Function .onInit
  ; Silent runs (/S) are for scripted reinstalls and skip the question.
  IfSilent done
  MessageBox MB_YESNO|MB_ICONEXCLAMATION|MB_DEFBUTTON2 \
    "This permanently removes BrainStore Agency from this PC: its services, program, local database and shortcuts.$\r$\n$\r$\nAnything entered on this PC that has not yet reached the online company is lost. Check on the agency's status page that nothing is waiting to synchronize.$\r$\n$\r$\nRemove BrainStore Agency now?" \
    IDYES done
  Abort
  done:
FunctionEnd

Section "Cleanup"
  InitPluginsDir
  SetOutPath "$PLUGINSDIR"
  File "cleanup.ps1"
  nsExec::ExecToLog '"$SYSDIR\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass -File "$PLUGINSDIR\cleanup.ps1"'
  Pop $0
  SetOutPath "$TEMP"
  StrCmp $0 "0" removed
    SetErrorLevel 1
    IfSilent +2
    MessageBox MB_ICONSTOP "Some items could not be removed. Restart the PC and run the cleaner again."
    Return
  removed:
  IfSilent +2
  MessageBox MB_ICONINFORMATION "BrainStore Agency was removed. You can now run the installer again."
SectionEnd
