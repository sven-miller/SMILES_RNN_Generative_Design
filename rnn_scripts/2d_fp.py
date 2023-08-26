import glob
import argparse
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
    
    parser.add_argument('-queries', metavar='QUERY', type=str, nargs='+',
                        help='input query files')
    
    parser.add_argument('-database', metavar='DB', type=str,
                        help='input database file')

    args = parser.parse_args()


    query_files = args.queries

    queries = [get_mol(q)[0] for q in query_files]
    queries = {k:v for k, v in queries if v is not None}
    queries_fps = {k:get_fp(v) for k,v in queries.items()}

    database = get_mol(args.database)
    database = {k:v for k, v in database if v is not None}
    database_fps = {k:get_fp(v) for k,v in database.items()}

    scores = []

    for qname, qfp in queries_fps.items():

        s = DataStructs.BulkTanimotoSimilarity(qfp, list(database_fps.values()))
        s = list(zip([qname] * len(s), database_fps.keys(), s))
        scores += s
        
    scores = pd.DataFrame(scores, columns=["Template", "Mol", "Tanimoto2D"])
    print(scores.shape)
    scores = scores.sort_values("Tanimoto2D", ascending=False).drop_duplicates("Mol")
    print(scores.shape)
    scores = scores.to_csv(args.database.split(".")[0] + "_2D.csv", index=False)
