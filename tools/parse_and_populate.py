#!/usr/bin/env python3
import re
import json
import argparse
import os
from pathlib import Path

def find_first_number(text, patterns):
    for pat in patterns:
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            num = m.group(1).replace(',', '')
            try:
                return float(num)
            except:
                continue
    return None

def parse_file(path):
    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
        txt = f.read()
    results = {}
    # fuel in liters
    fuel = find_first_number(txt, [r"(\d[\d,\.]+)\s*(리터|L|리터)", r"연료[:\s]*(\d[\d,\.]+)"])
    if fuel:
        results['fuel_liters'] = fuel
    # electricity in kWh
    elec = find_first_number(txt, [r"(\d[\d,\.]+)\s*(kwh|kW·h|kW h)", r"전력[:\s]*(\d[\d,\.]+)"])
    if elec:
        results['electricity_kwh'] = elec
    # travel km
    km = find_first_number(txt, [r"(\d[\d,\.]+)\s*(km|킬로미터|km\.)", r"출장[:\s]*(\d[\d,\.]+)"])
    if km:
        results['business_travel_km'] = km
    return results

def main():
    parser = argparse.ArgumentParser(description='Parse extracted text to populate sample_input')
    parser.add_argument('-i', '--indir', default='extracted_text', help='Directory with extracted text files')
    parser.add_argument('-o', '--out', default='sample_input_auto.json', help='Output JSON file')
    args = parser.parse_args()

    indir = Path(args.indir)
    combined = {'scope1': {}, 'scope2': {}, 'scope3': {}}
    if not indir.exists():
        print(f'Input dir {indir} not found')
        return
    for p in indir.glob('*.txt'):
        parsed = parse_file(p)
        if 'fuel_liters' in parsed:
            combined['scope1'].setdefault('fuel_liters', 0)
            combined['scope1']['fuel_liters'] += parsed['fuel_liters']
        if 'electricity_kwh' in parsed:
            combined['scope2'].setdefault('electricity_kwh', 0)
            combined['scope2']['electricity_kwh'] += parsed['electricity_kwh']
        if 'business_travel_km' in parsed:
            combined['scope3'].setdefault('business_travel_km', 0)
            combined['scope3']['business_travel_km'] += parsed['business_travel_km']

    # Remove empty scopes
    for s in ['scope1','scope2','scope3']:
        if not combined[s]:
            combined.pop(s, None)

    with open(args.out, 'w', encoding='utf-8') as f:
        json.dump(combined, f, indent=2, ensure_ascii=False)

    print(f'Wrote {args.out}')

if __name__ == '__main__':
    main()
