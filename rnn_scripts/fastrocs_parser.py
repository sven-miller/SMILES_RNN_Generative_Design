import argparse
import pandas as pd

def read_csv(filename):

    data = pd.read_csv(filename)
    data["MolName"]  = data["Mol"].apply(lambda x: "_".join(x.split("_")[:2]))
    data["Template"] = filename.split("/")[-1].split(".")[0].split("__")[0]
    data["Batch"]    = filename.split("/")[-1].split(".")[0].split("__")[1]

    return data

if __name__ == '__main__':

    parser = argparse.ArgumentParser(description='Align conformers using FastROCS')
    
    parser.add_argument('-alignments', metavar='QUERY', type=str, nargs='+',
                        help='input query files')
    
    parser.add_argument('-output', type=str,
                        help='output for alignments')
        
    args = parser.parse_args()

    data = [read_csv(f) for f in args.alignments]
    data = pd.concat(data)

    data = data.sort_values("TanimotoCombo", ascending=False)
    data = data.drop_duplicates("MolName")

    data.columns = ["MolConf", "TanimotoShape", "TanimotoColor", "TanimotoCombo", "Mol", "Template", "Batch"]
    data.to_csv(args.output, index=False)

