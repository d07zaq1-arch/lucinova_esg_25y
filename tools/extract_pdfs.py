#!/usr/bin/env python3
import os
import argparse
from pathlib import Path

try:
    import fitz
except ImportError:
    fitz = None

from pdfminer.high_level import extract_text


def extract_with_fitz(pdf_path):
    if fitz is None:
        return None
    try:
        doc = fitz.open(pdf_path)
        pages = []
        for page in doc:
            pages.append(page.get_text('text'))
        return '\n'.join(pages)
    except Exception:
        return None


def extract(pdf_path, out_dir):
    text = None
    if fitz is not None:
        text = extract_with_fitz(pdf_path)
    if not text:
        try:
            text = extract_text(pdf_path)
        except Exception as e:
            print(f"Failed to extract {pdf_path}: {e}")
            return
    if not text:
        print(f"No text extracted from {pdf_path}")
        return
    base = os.path.splitext(os.path.basename(pdf_path))[0]
    out_path = os.path.join(out_dir, base + '.txt')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(text)
    print(f'Wrote {out_path}')

def main():
    parser = argparse.ArgumentParser(description='Extract text from PDFs')
    parser.add_argument('paths', nargs='+', help='PDF files or directories')
    parser.add_argument('-o', '--out', default='extracted_text', help='Output directory')
    args = parser.parse_args()
    os.makedirs(args.out, exist_ok=True)
    for p in args.paths:
        if os.path.isdir(p):
            for fname in os.listdir(p):
                if fname.lower().endswith('.pdf'):
                    extract(os.path.join(p, fname), args.out)
        else:
            extract(p, args.out)

if __name__ == '__main__':
    main()
