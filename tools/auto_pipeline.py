#!/usr/bin/env python3
import argparse
import subprocess
from pathlib import Path


def run_command(cmd):
    print('Running:', ' '.join(cmd))
    result = subprocess.run(cmd, shell=False)
    if result.returncode != 0:
        raise SystemExit(f'Command failed: {cmd}')


def main():
    parser = argparse.ArgumentParser(description='Run full PDF extraction, parsing, and emissions calculation pipeline')
    parser.add_argument('-d', '--pdf-dir', default='.', help='Directory containing PDF files')
    parser.add_argument('-o', '--output-dir', default='pipeline_output', help='Output directory for extracted text and results')
    parser.add_argument('-f', '--factors', default='factors.json', help='Emission factors JSON file')
    parser.add_argument('--input-json', default='sample_input_auto.json', help='Auto-generated input JSON file')
    parser.add_argument('--results', default='results_auto.json', help='Emissions results JSON file')
    args = parser.parse_args()

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    extracted_dir = out_dir / 'extracted_text'
    extracted_dir.mkdir(exist_ok=True)

    print('Step 1: Extracting PDFs')
    run_command(['python', 'tools/extract_pdfs.py', str(Path(args.pdf_dir).resolve()), '-o', str(extracted_dir)])

    print('Step 2: Summarizing extracted text')
    summary_json = out_dir / 'extracted_summary.json'
    summary_md = out_dir / 'extracted_summary.md'
    run_command(['python', 'tools/summarize_extracted_text.py', '-i', str(extracted_dir), '-o', str(summary_json), '-m', str(summary_md)])

    print('Step 3: Parsing extracted text to input JSON')
    run_command(['python', 'tools/parse_and_populate.py', '-i', str(extracted_dir), '-o', str(Path(args.input_json).resolve())])

    print('Step 4: Running emissions calculation')
    run_command(['python', 'emissions_calculator.py', '-i', str(Path(args.input_json).resolve()), '-f', str(Path(args.factors).resolve()), '-o', str(Path(args.results).resolve())])

    print('Pipeline complete')
    print('Generated:')
    print(' -', (extracted_dir).resolve())
    print(' -', Path(args.input_json).resolve())
    print(' -', Path(args.results).resolve())


if __name__ == '__main__':
    main()
