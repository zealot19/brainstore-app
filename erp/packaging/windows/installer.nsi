Unicode True
!include "MUI2.nsh"
!include "nsDialogs.nsh"
!include "FileFunc.nsh"
Var Uplink
Var UplinkField
Var Lan
Var LanField
!ifndef VERSION
!error "VERSION required"
!endif
!ifndef PAYLOAD
!error "PAYLOAD required"
!endif
Name "BrainStore Agency"
OutFile "BrainStore-Agency-Setup-${VERSION}-win64.exe"
InstallDir "$PROGRAMFILES64\BrainStore\Agency"
RequestExecutionLevel admin
!insertmacro MUI_PAGE_WELCOME
Page custom UplinkPage UplinkPageLeave
Page custom LanPage LanPageLeave
!insertmacro MUI_PAGE_INSTFILES
!define MUI_FINISHPAGE_RUN
!define MUI_FINISHPAGE_RUN_TEXT "Open agency setup and enter the software licence and synchronization token"
!define MUI_FINISHPAGE_RUN_FUNCTION OpenAgencySetup
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "English"
Function UplinkPage
  !insertmacro MUI_HEADER_TEXT "BrainStore HTTPS uplink" "Use the service address supplied by your organization."
  nsDialogs::Create 1018
  Pop $0
  ${NSD_CreateLabel} 0 0 100% 24u "HTTPS uplink (example: https://erp.example.com)"
  Pop $0
  ${NSD_CreateText} 0 28u 100% 14u "$Uplink"
  Pop $UplinkField
  nsDialogs::Show
FunctionEnd
Function UplinkPageLeave
  ${NSD_GetText} $UplinkField $Uplink
  StrCpy $0 $Uplink 8
  StrCmp $0 "https://" +3
    MessageBox MB_ICONEXCLAMATION|MB_OK "Enter the HTTPS origin supplied by your organization."
    Abort
FunctionEnd
Function LanPage
  !insertmacro MUI_HEADER_TEXT "Branch server" "Let the other computers of this branch use BrainStore through this one."
  nsDialogs::Create 1018
  Pop $0
  ${NSD_CreateLabel} 0 0 100% 36u "When checked, the paired agency listens on the local network (port 8790) and Windows Firewall allows it on private and domain networks only. Other computers then open http://<this computer>:8790/ in a browser."
  Pop $0
  ${NSD_CreateCheckbox} 0 44u 100% 12u "Serve the other computers of this branch (local network)"
  Pop $LanField
  StrCmp $Lan "0" +2
    ${NSD_Check} $LanField
  nsDialogs::Show
FunctionEnd
Function LanPageLeave
  ${NSD_GetState} $LanField $0
  StrCpy $Lan "0"
  StrCmp $0 ${BST_CHECKED} 0 +2
    StrCpy $Lan "1"
FunctionEnd
Function OpenAgencySetup
  ExecShell "open" "http://localhost:8790/setup/"
FunctionEnd
Function .onInit
  ${GetParameters} $0
  ; GetOptions uses the first character as its delimiter. HTTPS contains slashes.
  StrCpy $0 " $0"
  ${GetOptions} $0 " /UPLINK=" $Uplink
  ; Branch server by default; /LOCAL_ONLY keeps the agency on this computer only.
  StrCpy $Lan "1"
  ClearErrors
  ${GetOptions} $0 " /LOCAL_ONLY" $1
  IfErrors +2
    StrCpy $Lan "0"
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
  StrCpy $0 $Uplink 8
  StrCmp $0 "https://" +4
    MessageBox MB_ICONSTOP|MB_OK "An HTTPS uplink is required. For silent setup use /UPLINK=https://your-host." /SD IDOK
    SetErrorLevel 1
    Quit
  ; Pass only the public origin to the provisioning child. No shell interpolation.
  StrCpy $0 $Uplink
  System::Call 'kernel32::SetEnvironmentVariableW(w "BRAINSTORE_UPLINK_URL", w r0)i.r1'
  StrCmp $1 0 0 +3
    SetErrorLevel 1
    Quit
  System::Call 'kernel32::SetEnvironmentVariableW(w "BRAINSTORE_LAN", w "$Lan")i.r1'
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
