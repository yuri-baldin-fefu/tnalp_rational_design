from pymol import cmd
import argparse

def get_residues(filepath: str) -> None:
    """Выводит список остатков сайта димеризации"""

    cmd.load(filepath, 'structure')
    cmd.select('interface', 'byres (chain A within 4.0 of chain B)')
    residues = set()
    cmd.iterate('interface', "residues.add((resn, resi))", space={"residues": residues})
    res_sort = sorted(list(residues), key=lambda x: int(x[1]))
    print(res_sort)

    with open('NoChange.txt', 'w') as f:
        one_letter = {'VAL': 'V', 'ILE': 'I', 'LEU': 'L', 'GLU': 'E', 'GLN': 'Q', 'ASP': 'D', 'ASN': 'N', 'HIS': 'H',
                      'TRP': 'W', 'PHE': 'F', 'TYR': 'Y', 'ARG': 'R', 'LYS': 'K', 'SER': 'S', 'THR': 'T', 'MET': 'M',
                      'ALA': 'A', 'GLY': 'G', 'PRO': 'P', 'CYS': 'C'}

        res_refactor = [(residue[1], one_letter[residue[0]]) for residue in res_sort]
        for residue in res_refactor:
            line = f"{residue[0]}" + f"{residue[1]}"
            f.write(f"{line:<10} # Dimerization site\n")
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('-i', '--input',type=str)
    args = parser.parse_args()
    get_residues(args.input)