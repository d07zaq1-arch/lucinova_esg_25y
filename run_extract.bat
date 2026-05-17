@echo off
python tools\extract_pdfs.py "%~dp0" -o "%~dp0extracted_text"
echo Extraction complete.
pause
