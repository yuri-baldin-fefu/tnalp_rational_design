import json
import pandas as pd
from pathlib import Path
import argparse

def parse_interproscan(filepath: Path, output: Path):
    """Documentation"""

    with open(filepath, 'r') as f:
        data = json.load(f)
    parsed_results = []

    for result in data['results']:
        seq_id = result['xref'][0]['id']
        for match in result.get('matches', []):
            parsed_results.append({
                'sequence_id': seq_id,
                'signature_accession': match['signature']['accession'],
                'signature_name': match['signature']['name'],
                'database': match['signature']['signatureLibraryRelease']['library'],
                'e_value': match['locations'][0].get('evalue'),
                'start': match['locations'][0]['start'],
                'end': match['locations'][0]['end']
            })

    sorted_results = sorted(parsed_results, reverse=True, key=lambda x: x['end'] - x['start'])
    df = pd.DataFrame(sorted_results)

    df.to_csv(output, index=False, encoding='utf-8-sig')

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('-i', '--input',type=Path)
    parser.add_argument('-o', '--output', type=Path)
    args = parser.parse_args()
    parse_interproscan(args.input, args.output)


