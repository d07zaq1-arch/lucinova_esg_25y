@echo off
setlocal
set "SCRIPT_DIR=%~dp0"
set "JAVA_CMD=java"
if defined JAVA_HOME (
    set "JAVA_CMD=%JAVA_HOME%\bin\java"
) else (
    if exist "C:\Program Files\Microsoft\jdk-17.0.19.10-hotspot\bin\java.exe" (
        set "JAVA_CMD=C:\Program Files\Microsoft\jdk-17.0.19.10-hotspot\bin\java.exe"
    )
)
cd /d "%SCRIPT_DIR%java"
if not exist "target\emissions-calculator-0.1.0-shaded.jar" (
    echo Building Java calculator...
    call "java\maven\apache-maven-3.9.11\bin\mvn.cmd" package
    if errorlevel 1 exit /b %errorlevel%
)
"%JAVA_CMD%" -jar "target\emissions-calculator-0.1.0-shaded.jar" -i "..\sample_input.json" -f "..\factors.json" -o "..\results_java.json"
if errorlevel 1 exit /b %errorlevel%
echo Output written to ..\results_java.json
endlocal
