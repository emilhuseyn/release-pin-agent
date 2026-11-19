@echo off
rem Two runs for the demo video: a real Gonka commit (FAIL), then the fix branch (PASS).
rem Needs LM Studio serving qwen/qwen3-4b on port 1234, and the .venv from README "Run it".
if "%LMSTUDIO_API_KEY%"=="" set LMSTUDIO_API_KEY=lm-studio
set OPENMINION_HOME=%~dp0demo
cd /d %~dp0
echo === Run 1: gonka-ai/gonka @ aa3c763 ===
.venv\Scripts\python agent.py gonka-ai/wasmvm v2.2.10-gonka.1 gonka-ai/gonka aa3c763ab814aa1af9694de76df6fe7dabd3ef50
pause
echo === Run 2: emilhuseyn/gonka @ bugfix/libwasmvm-checksum-all-targets ===
.venv\Scripts\python agent.py gonka-ai/wasmvm v2.2.10-gonka.1 emilhuseyn/gonka bugfix/libwasmvm-checksum-all-targets
