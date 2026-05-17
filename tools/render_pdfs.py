#!/usr/bin/env python3
import os
import argparse

try:
    import fitz
except ImportError:
    fitz = None


def render_pdf(pdf_path, out_dir, zoom=2.0):
    if fitz is None:
        raise RuntimeError('PyMuPDF (fitz) is required for rendering PDFs')
    doc = fitz.open(pdf_path)
    base = os.path.splitext(os.path.basename(pdf_path))[0]
    pdf_out_dir = os.path.join(out_dir, base)
    os.makedirs(pdf_out_dir, exist_ok=True)
    mat = fitz.Matrix(zoom, zoom)
    for i, page in enumerate(doc, start=1):
        pix = page.get_pixmap(matrix=mat)
        out_path = os.path.join(pdf_out_dir, f'page_{i:03d}.png')
        pix.save(out_path)
        print(f'Wrote {out_path}')


def main():
    parser = argparse.ArgumentParser(description='Render PDF pages to PNG images')
    parser.add_argument('paths', nargs='+', help='PDF files or directories')
    parser.add_argument('-o', '--out', default='rendered_pages', help='Output directory')
    parser.add_argument('--zoom', type=float, default=2.0, help='Zoom factor for page rendering')
    args = parser.parse_args()
    if fitz is None:
        print('Error: PyMuPDF is not installed. Install it with pip install PyMuPDF')
        return
    os.makedirs(args.out, exist_ok=True)
    for p in args.paths:
        if os.path.isdir(p):
            for fname in os.listdir(p):
                if fname.lower().endswith('.pdf'):
                    render_pdf(os.path.join(p, fname), args.out, zoom=args.zoom)
        else:
            render_pdf(p, args.out, zoom=args.zoom)

if __name__ == '__main__':
    main()
