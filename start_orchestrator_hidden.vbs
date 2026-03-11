' Digital FTE Orchestrator Hidden Launcher
' Version: 1.0.0
' Created: 2026-02-20
' Purpose: Launch orchestrator without showing console window

Set WshShell = CreateObject("WScript.Shell")

' Get the directory where this script is located
scriptDir = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)

' Path to the batch file
batchFile = scriptDir & "\start_orchestrator.bat"

' Run the batch file hidden (0 = hidden, False = don't wait)
WshShell.Run """" & batchFile & """", 0, False

' Clean up
Set WshShell = Nothing
