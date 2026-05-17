#!/usr/bin/env python3
import json
import argparse
from pathlib import Path

def load_json(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def compute_scope(scope_dict, factors):
    total = 0.0
    breakdown = {}
    for key, qty in scope_dict.items():
        factor = factors.get(key)
        if factor is None:
            print(f'Warning: no factor for "{key}", skipping')
            continue
        value = qty * factor
        breakdown[key] = {'quantity': qty, 'factor': factor, 'emissions_kgCO2e': value}
        total += value
    return total, breakdown

def main():
    parser = argparse.ArgumentParser(description='Simple Scope 1/2/3 emissions calculator')
    parser.add_argument('--input', '-i', required=True, help='Input JSON with scope data')
    parser.add_argument('--factors', '-f', required=True, help='JSON with emission factors (kgCO2e per unit)')
    parser.add_argument('--output', '-o', default='emissions_result.json', help='Output JSON file')
    args = parser.parse_args()

    data = load_json(args.input)
    factors = load_json(args.factors)

    results = {}
    grand_total = 0.0
    for scope in ['scope1', 'scope2', 'scope3']:
        scope_data = data.get(scope, {})
        total, breakdown = compute_scope(scope_data, factors)
        results[scope] = {'total_kgCO2e': total, 'breakdown': breakdown}
        grand_total += total

    results['grand_total_kgCO2e'] = grand_total

    out_path = Path(args.output)
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f'Wrote results to {out_path} (grand total {grand_total:.2f} kgCO2e)')

if __name__ == '__main__':
    main()
