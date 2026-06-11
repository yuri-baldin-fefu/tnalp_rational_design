import pandas as pd
from pymol import cmd

COLORS = {
    '1': 'forest',
    '2': 'smudge',
    '3': 'splitpea',
    '4': 'palegreen',
    '5': 'white',
    '6': 'darksalmon',
    '7': 'salmon',
    '8': 'tv_red',
    '9': 'firebrick'
}

@cmd.extend
def parse_consurf(filepath: str):
    df = pd.read_csv(filepath)
    df = df.to_dict()
    for i in range(len(df['pos'])):
        color = COLORS[str(df['ConSurf grade'][i])]
        cmd.color(color, f"resi {df['pos'][i]}")
