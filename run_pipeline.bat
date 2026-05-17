@echo off
python tools\auto_pipeline.py -d "%~dp0" -o "%~dp0pipeline_output" -f "%~dp0factors.json" --input-json "%~dp0sample_input_auto.json" --results "%~dp0results_auto.json"
echo Pipeline complete.
pause
