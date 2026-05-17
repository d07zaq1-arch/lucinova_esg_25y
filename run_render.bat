@echo off
python tools\render_pdfs.py "%~dp0" -o "%~dp0rendered_pages"
echo Render complete.
pause
