@echo off
rem Copies the SSH key and setup script to the VM, then runs the script.
set VMIP=192.168.176.128
set /p U=Ubuntu username: 
scp -o StrictHostKeyChecking=accept-new "%USERPROFILE%\.ssh\eramba_vm.pub" "%~dp001_prepare_vm.sh" %U%@%VMIP%:
if errorlevel 1 goto fail
ssh -t %U%@%VMIP% "bash ~/01_prepare_vm.sh"
if errorlevel 1 goto fail
echo Termine
goto :eof
:fail
echo Echec : voir le message ci-dessus
