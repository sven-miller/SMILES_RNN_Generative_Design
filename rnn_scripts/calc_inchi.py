import argparse
import swifter
import pandas as pd
from rdkit import Chem

def get_inchi(smiles):

    mol = Chem.MolFromSmiles(smiles)

    if mol is None:
        return None

    return Chem.MolToInchiKey(mol)



if __name__ == "__main__":

    parser = argparse.ArgumentParser(description='Calculate QED')
    
    parser.add_argument('-new-smiles', type=str)
    parser.add_argument('-novel-smiles', type=str)
    parser.add_argument('-inchi-keys', type=str)

    args = parser.parse_args()

    new_smiles = pd.read_csv(args.new_smiles, sep=" ", header=None)
    new_smiles.columns = ["Smiles", "Mol"]
    new_smiles["InchiKey"] = new_smiles["Smiles"].swifter.apply(get_inchi)
    new_smiles = new_smiles[~new_smiles["InchiKey"].isna()]

    inchi_keys = open(args.inchi_keys, "r").read().split("\n")
    inchi_keys = list(filter(lambda x: x != "", inchi_keys))

    new_smiles = new_smiles[~new_smiles["InchiKey"].isin(inchi_keys)]

    new_smiles[["Smiles", "Mol"]].to_csv(args.novel_smiles)

    inchi_keys = set(inchi_keys + new_smiles["InchiKey"].tolist())

    open(args.inchi_keys, "w").write("\n".join(inchi_keys))

