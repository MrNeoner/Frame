[Setup]
AppId={{F4A92C18-7D3B-4E91-8A42-9C1E5F0B3D22}
AppName=Frame
AppVersion=1.0.0
AppPublisher=MrNeoner
AppPublisherURL=https://github.com/MrNeoner/frame
DefaultDirName=D:\Frame
DefaultGroupName=Frame
AllowNoIcons=yes
OutputDir=D:\frame
OutputBaseFilename=Frame_Setup
SetupIconFile=D:\frame\icon.ico
UninstallDisplayIcon={app}\Frame.exe
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
DisableProgramGroupPage=yes

[Languages]
Name: "russian"; MessagesFile: "compiler:Languages\Russian.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "autostart"; Description: "Запускать FRAME вместе с Windows / Launch FRAME on Windows startup"; GroupDescription: "Автозапуск / Startup"; Flags: unchecked
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
Source: "D:\frame\dist\Frame\*"; DestDir: "{app}"; Excludes: "config.json"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{userprograms}\Frame"; Filename: "{app}\Frame.exe"; IconFilename: "{app}\Frame.exe"
Name: "{userdesktop}\Frame"; Filename: "{app}\Frame.exe"; IconFilename: "{app}\Frame.exe"; Tasks: desktopicon
Name: "{userstartup}\Frame"; Filename: "{app}\Frame.exe"; IconFilename: "{app}\Frame.exe"; Tasks: autostart

[Run]
Filename: "{app}\Frame.exe"; Description: "{cm:LaunchProgram,Frame}"; Flags: nowait postinstall skipifsilent
