#define MyAppName "Emp Post Studio"
#define MyAppVersion "1.0.1"
#define MyAppPublisher "the Strelema"
#define MyAppExeName "Emp_Post_Studio.exe"

[Setup]
AppId={{E8F4A74D-91D0-4E71-A2B5-123456789ABC}}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\{#MyAppName}
DefaultGroupName={#MyAppName}
OutputDir=Installer
OutputBaseFilename=EmpPostStudio_Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=admin
ArchitecturesInstallIn64BitMode=x64
DisableProgramGroupPage=yes
UninstallDisplayIcon={app}\{#MyAppExeName}

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a Desktop shortcut"; GroupDescription: "Additional icons:"; Flags: unchecked

[Files]

; Copy EVERYTHING from dist\server
Source: "dist\server\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]

Name: "{group}\Emp Post Studio"; Filename: "{app}\launcher.exe"

Name: "{autodesktop}\Emp Post Studio"; Filename: "{app}\launcher.exe"; Tasks: desktopicon

[Run]

Filename: "{app}\launcher.exe"; Description: "Launch Emp Post Studio"; Flags: nowait postinstall skipifsilent