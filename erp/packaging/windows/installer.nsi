Unicode True
!include "MUI2.nsh"
!ifndef VERSION
!error "VERSION required"
!endif
!ifndef PAYLOAD
!error "PAYLOAD required"
!endif
!ifdef RELEASE_CONFIGURED
!define CANDIDATE_SUFFIX ""
!else
!define CANDIDATE_SUFFIX "-unconfigured"
!endif
Name "BrainStore Agency (unsigned internal test${CANDIDATE_SUFFIX})"
OutFile "BrainStore-Agency-Setup-${VERSION}-win64-unsigned-internal${CANDIDATE_SUFFIX}.exe"
InstallDir "$PROGRAMFILES64\BrainStore\Agency"
RequestExecutionLevel admin
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "English"
Function .onInit
  StrCpy $INSTDIR "$PROGRAMFILES64\BrainStore\Agency"
FunctionEnd
Section "Agency"
  ; Never overwrite an installed app until the integrated update gate is available.
  IfFileExists "$INSTDIR\BrainStoreAgency.exe" 0 +3
    MessageBox MB_ICONSTOP "Existing installation requires the approved backup/update procedure. Data is preserved."
    Abort
  SetShellVarContext all
  SetOutPath "$INSTDIR"
  File /r "${PAYLOAD}\*"
  WriteUninstaller "$INSTDIR\Uninstall.exe"
  CreateDirectory "$SMPROGRAMS\BrainStore Agency"
  WriteINIStr "$SMPROGRAMS\BrainStore Agency\Open Brainstore.url" "InternetShortcut" "URL" "http://localhost:8790/"
  nsExec::ExecToStack '"$INSTDIR\BrainStoreAgency.exe" setup --initialize --postgres-bin "$INSTDIR\postgresql\bin" --data-dir "$APPDATA\BrainStore\Agency" --non-interactive'
  Pop $0
  Pop $1
  StrCmp $0 "0" +3
    MessageBox MB_ICONSTOP "Agency provisioning failed. Data is preserved; consult setup support."
    Abort
  nsExec::ExecToStack '"$SYSDIR\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass -File "$INSTDIR\service.ps1" -Action Install -AppDir "$INSTDIR"'
  Pop $0
  Pop $1
  StrCmp $0 "0" +3
    MessageBox MB_ICONSTOP "Service activation failed. Data is preserved."
    Abort
  WriteINIStr "$DESKTOP\Brainstore.url" "InternetShortcut" "URL" "http://localhost:8790/"
SectionEnd
Section "Uninstall"
  SetShellVarContext all
  nsExec::ExecToStack '"$SYSDIR\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass -File "$INSTDIR\service.ps1" -Action Remove -AppDir "$INSTDIR"'
  Pop $0
  Pop $1
  StrCmp $0 "0" +3
    MessageBox MB_ICONSTOP "Services could not stop. Files and data are preserved."
    Abort
  Delete "$DESKTOP\Brainstore.url"
  RMDir /r "$SMPROGRAMS\BrainStore Agency"
  ; Only application files. No operation may remove ProgramData.
  RMDir /r "$INSTDIR"
SectionEnd
