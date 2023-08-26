import glob
import argparse
import swifter
import pandas as pd
import multiprocessing

from rdkit import Chem
from rdkit.Chem import QED

def get_qed(smiles):

    try:
        mol = Chem.MolFromSmiles(smiles)
        return QED.qed(mol)
    except:
        return None


if __name__ == '__main__':

    parser = argparse.ArgumentParser(description='Calculate QED')
    
    parser.add_argument('-smiles', metavar='DB', type=str,
                        help='input database file')

    args = parser.parse_args()

    with multiprocessing.Pool(32) as pool:
        database = pd.read_csv(args.smiles, sep=" ", header=None)
        database.columns = ["Smiles", "Mol"]
        database["QED"] = database["Smiles"].swifter.apply(get_qed)    
        database.to_csv(args.smiles.split(".")[0] + "_QED.csv", index=False)
