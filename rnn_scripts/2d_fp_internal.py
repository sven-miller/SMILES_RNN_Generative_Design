import glob
import random
import argparse
import numpy as np
import pandas as pd


from rdkit import Chem
from rdkit import DataStructs
from rdkit.Chem import AllChem


def get_mol(filename):

    mols = []
    smis = open(filename, "r").read().split("\n")

    for s in smis:

        if s == "":
            continue

        try:
            mol = (s.split(" ")[-1], Chem.MolFromSmiles(s))
        except:
            mol = (s.split(" ")[-1], None)

        mols.append(mol)

    return mols


def get_fp(mol):
    return AllChem.GetMorganFingerprint(mol, 2)



if __name__ == '__main__':

    parser = argparse.ArgumentParser(description='Calculate 2D Tanimoto Similarity')
    
    parser.add_argument('-smiles', type=str)
    parser.add_argument('-size', type=int)


    args = parser.parse_args()
    database = get_mol(args.smiles)
    database = {k:v for k, v in database if v is not None}

    if args.size is not None:
        database = dict(random.sample(database.items(), args.size))


    database = {k:get_fp(v) for k,v in database.items()}

    database_names = list(database.keys())
    database_fps = list(database.values())

    scores = []

    for i, qname in enumerate(database_names):
        s = DataStructs.BulkTanimotoSimilarity(database_fps[i], database_fps[i+1:])
        # s = list(zip([qname] * len(s), database_names[i+1:], s))
        scores += s

    scores = np.array(scores)
       
    print("Median:", np.median(scores)) 
    print("Average:", np.mean(scores)) 
    print("Min:", np.min(scores)) 
    print("Max:", np.max(scores)) 
    
