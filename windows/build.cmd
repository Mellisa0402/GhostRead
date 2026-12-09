@echo off
setlocal
cd /d "%~dp0"
for %%L in (kernel32 user32 gdi32 comdlg32 shell32) do (
  lld-link /lib /def:%%L.def /machine:x64 /out:%%L.lib || exit /b 1
)
clang --target=x86_64-pc-windows-msvc -ffreestanding -fno-builtin -fno-stack-protector -mno-stack-arg-probe -O2 -c main.c -o main.obj || exit /b 1
lld-link /entry:mainCRTStartup /subsystem:windows /nodefaultlib /out:GhostRead.exe main.obj kernel32.lib user32.lib gdi32.lib comdlg32.lib shell32.lib || exit /b 1
