; Desktop Island 1.0 - per-user Windows setup
; Compile only after the Windows application build and dependency smoke test.
#define MyAppName "Desktop Island"
#define MyAppVersion "1.0.0"
#define MyAppExeName "DesktopIsland.exe"

[Setup]
AppId={{4A156B2A-FDD7-49E6-A80E-BD56C9296B48}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
DefaultDirName={localappdata}\Programs\DesktopIsland
DefaultGroupName={#MyAppName}
DisableDirPage=yes
DisableProgramGroupPage=yes
DisableWelcomePage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible and not arm64
MinVersion=10.0.22000
UseSetupLdr=yes
WizardStyle=modern
OutputDir=release
OutputBaseFilename=DesktopIslandSetup
SetupIconFile=desktop_island.ico
UninstallDisplayIcon={app}\{#MyAppExeName}
UninstallDisplayName={#MyAppName}
Compression=lzma2
SolidCompression=yes
CloseApplications=yes
RestartApplications=no
AppMutex=Local\DesktopIsland.Setup.4A156B2A
DisableStartupPrompt=yes

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Shortcuts:"; Flags: unchecked

[Files]
Source: "dist\DesktopIsland\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{userdesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Launch Desktop Island"; Flags: nowait postinstall skipifsilent

[Code]
const
  StartupKey = 'Software\Microsoft\Windows\CurrentVersion\Run';
  StartupValue = 'DesktopIsland';

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
  ExistingCommand: String;
  InstalledExe: String;
begin
  if CurUninstallStep = usUninstall then
  begin
    { Remove only an entry pointing to this installed executable.
      Do not remove an entry for a separate script or portable copy. }
    InstalledExe := ExpandConstant('{app}\DesktopIsland.exe');
    if RegQueryStringValue(HKCU, StartupKey, StartupValue, ExistingCommand) then
    begin
      if (CompareText(ExistingCommand, InstalledExe) = 0) or
        (CompareText(ExistingCommand, '"' + InstalledExe + '"') = 0) then
        RegDeleteValue(HKCU, StartupKey, StartupValue);
    end;
  end;
end;
