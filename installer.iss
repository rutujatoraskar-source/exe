#define MyAppName "Strelema Studio"
#define MyAppVersion "1.0.1"
#define MyAppPublisher "The Strelema"
#define MyAppExeName "launcher.exe"

[Setup]
AppId={{E8F4A74D-91D0-4E71-A2B5-123456789ABC}}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\{#MyAppName}
DefaultGroupName={#MyAppName}
OutputDir=Installer
OutputBaseFilename=StrelemaStudio_Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=admin
ArchitecturesInstallIn64BitMode=x64
DisableProgramGroupPage=yes
UninstallDisplayIcon={app}\{#MyAppExeName}
SetupIconFile=icon.ico

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a Desktop shortcut"; GroupDescription: "Additional icons:"; Flags: unchecked

[Files]
Source: "dist\server\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\Strelema Studio"; Filename: "{app}\launcher.exe"; IconFilename: "{app}\launcher.exe"; Tasks: desktopicon
Name: "{autodesktop}\Strelema Studio"; Filename: "{app}\launcher.exe"; IconFilename: "{app}\launcher.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\launcher.exe"; Description: "Launch Strelema Studio"; Flags: nowait postinstall skipifsilent