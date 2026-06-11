import json
from pymol import cmd
import random
import pandas as pd
import re
from pathlib import Path

@cmd.extend
def parse_interproscan(filepath: Path):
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

    for domain in sorted_results:
        selection = domain['signature_name']
        if not selection:
            continue
        clean_name = re.sub(r'[^a-z0-9]', '_', selection)
        clean_name = re.sub(r'_+', '_', clean_name)
        selection = clean_name.strip('_')
        if len(selection) > 30:
            selection = selection[:30]

        cmd.select(selection, f"resi {domain['start']}-{domain['end']} and chain A")

        color_name = f"randColor_{random.randint(1, 999999)}"
        cmd.set_color(color_name, [random.random() for i in range(3)])
        cmd.color(color_name, selection)

