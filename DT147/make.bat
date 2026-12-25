@echo off
set TARGET=%1
if "%TARGET%"=="" set TARGET=help
powershell -ExecutionPolicy Bypass -File "%~dp0make.ps1" %TARGET%
