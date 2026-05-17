@echo off
python tools\summarize_extracted_text.py -i "%~dp0extracted_text" -o "%~dp0pipeline_output\extracted_summary.json" -m "%~dp0pipeline_output\extracted_summary.md"
echo Summary complete.
pause
