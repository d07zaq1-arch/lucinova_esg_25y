#!/usr/bin/env python3
import re
import json
import argparse
from pathlib import Path

PATTERN_DEFINITIONS = [
    {
        'key': 'fuel_liters',
        'label': '연료(리터)',
        'patterns': [
            r"([\d,\.]+)\s*(리터|L)\s*(?:의)?\s*연료",
            r"연료\s*[:：]?\s*([\d,\.]+)\s*(리터|L)",
            r"([\d,\.]+)\s*(리터|L)\s*[\uB2E8\uC801\uC5B4]?",
        ],
        'unit': 'L',
    },
    {
        'key': 'electricity_kwh',
        'label': '전력(kWh)',
        'patterns': [
            r"([\d,\.]+)\s*(kwh|kW·h|kW h|kW)",
            r"전력\s*[:：]?\s*([\d,\.]+)\s*(kwh|kW)",
            r"전기\s*[:：]?\s*([\d,\.]+)\s*(kwh|kW)",
        ],
        'unit': 'kWh',
    },
    {
        'key': 'business_travel_km',
        'label': '출장/운송(km)',
        'patterns': [
            r"([\d,\.]+)\s*(km|킬로미터)",
            r"출장\s*[:：]?\s*([\d,\.]+)\s*(km|킬로미터)",
            r"운송\s*거리\s*[:：]?\s*([\d,\.]+)\s*(km|킬로미터)",
        ],
        'unit': 'km',
    },
    {
        'key': 'waste_tons',
        'label': '폐기물(톤)',
        'patterns': [
            r"([\d,\.]+)\s*(톤|t)",
            r"폐기물\s*[:：]?\s*([\d,\.]+)\s*(톤|t)",
        ],
        'unit': 'ton',
    },
    {
        'key': 'water_m3',
        'label': '용수(m³)',
        'patterns': [
            r"([\d,\.]+)\s*(m3|㎥|m³)",
            r"용수\s*[:：]?\s*([\d,\.]+)\s*(m3|㎥|m³)",
        ],
        'unit': 'm3',
    },
]

NUMBER_RE = re.compile(r"[\d,]+(?:\.\d+)?")


def normalize_number(value):
    return float(value.replace(',', ''))


def extract_values(text, patterns):
    values = []
    for pat in patterns:
        for match in re.finditer(pat, text, flags=re.IGNORECASE):
            num = match.group(1)
            try:
                values.append(normalize_number(num))
            except ValueError:
                continue
    return values


def summarize_file(path):
    text = path.read_text(encoding='utf-8', errors='ignore')
    results = {}
    for entry in PATTERN_DEFINITIONS:
        values = extract_values(text, entry['patterns'])
        if values:
            results[entry['key']] = {
                'label': entry['label'],
                'unit': entry['unit'],
                'values': values,
                'sum': sum(values),
            }
    return results


def build_markdown(report):
    lines = ['# 추출 텍스트 요약', '']
    for file_name, data in report.items():
        lines.append(f'## 파일: {file_name}')
        if not data:
            lines.append('- 주요 수치 항목을 찾지 못했습니다.')
            lines.append('')
            continue
        for key, details in data.items():
            values = ', '.join(str(v) for v in details['values'])
            lines.append(f'- **{details["label"]}** ({details["unit"]}): {values} → 합계 {details["sum"]}')
        lines.append('')
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description='Summarize extracted PDF text files')
    parser.add_argument('-i', '--indir', default='extracted_text', help='Directory containing extracted text files')
    parser.add_argument('-o', '--out', default='extracted_summary.json', help='Output JSON file')
    parser.add_argument('-m', '--markdown', default='extracted_summary.md', help='Output markdown summary file')
    args = parser.parse_args()

    indir = Path(args.indir)
    if not indir.exists():
        print(f'Input directory not found: {indir}')
        return

    report = {}
    for path in sorted(indir.glob('*.txt')):
        report[path.name] = summarize_file(path)

    with open(args.out, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    with open(args.markdown, 'w', encoding='utf-8') as f:
        f.write(build_markdown(report))

    print(f'Wrote summary JSON to {args.out} and markdown to {args.markdown}')


if __name__ == '__main__':
    main()
