@echo off
setlocal

set "COMSOL_SERVER=D:\COMSOL6.3\comsol\COMSOL63\Multiphysics\bin\win64\comsolmphserver.exe"

"%COMSOL_SERVER%" -multi on -port 2036
