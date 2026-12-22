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
!macro FailSetup MESSAGE
  FileOpen $2 "$INSTDIR\setup-failure.log" w
  FileWrite $2 "$1$\r$\n"
  FileClose $2
  SetErrorLevel 1
  MessageBox MB_OK|MB_ICONSTOP "${MESSAGE}" /SD IDOK
  Quit
!macroend
Section "Agency"
  ; Never overwrite an installed app until the integrated update gate is available.
  IfFileExists "$INSTDIR\BrainStoreAgency.exe" 0 fresh_install
    StrCpy $1 "Existing installation requires controlled repair; data preserved."
    !insertmacro FailSetup "Existing installation requires the approved backup/update procedure. Data is preserved."
  fresh_install:
  SetShellVarContext all
  SetOutPath "$INSTDIR"
  File /r "${PAYLOAD}\*"
  WriteUninstaller "$INSTDIR\Uninstall.exe"
  CreateDirectory "$SMPROGRAMS\BrainStore Agency"
  WriteINIStr "$SMPROGRAMS\BrainStore Agency\Open Brainstore.url" "InternetShortcut" "URL" "http://localhost:8790/"
  nsExec::ExecToStack '"$INSTDIR\BrainStoreAgency.exe" setup --initialize --postgres-bin "$INSTDIR\postgresql\bin" --data-dir "$APPDATA\BrainStore\Agency" --non-interactive'
  Pop $0
  Pop $1
  StrCmp $0 "0" provisioned
    !insertmacro FailSetup "Agency provisioning failed. Data is preserved; consult setup support."
  provisioned:
  nsExec::ExecToStack '"$SYSDIR\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass -File "$INSTDIR\service.ps1" -Action Install -AppDir "$INSTDIR"'
  Pop $0
  Pop $1
  StrCmp $0 "0" activated
    !insertmacro FailSetup "Service activation failed. Data is preserved."
  activated:
  WriteINIStr "$DESKTOP\Brainstore.url" "InternetShortcut" "URL" "http://localhost:8790/"
SectionEnd
Section "Uninstall"
  SetShellVarContext all
  nsExec::ExecToStack '"$SYSDIR\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass -File "$INSTDIR\service.ps1" -Action Remove -AppDir "$INSTDIR"'
  Pop $0
  Pop $1
  StrCmp $0 "0" services_stopped
    !insertmacro FailSetup "Services could not stop. Files and data are preserved."
  services_stopped:
  Delete "$DESKTOP\Brainstore.url"
  RMDir /r "$SMPROGRAMS\BrainStore Agency"
  ; Only application files. No operation may remove ProgramData.
  RMDir /r "$INSTDIR"
SectionEnd
