@echo off
python emissions_calculator.py -i "%~dp0sample_input_auto.json" -f "%~dp0factors.json" -o "%~dp0results_auto.json"
echo Calculation complete.
pause
