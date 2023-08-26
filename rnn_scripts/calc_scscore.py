import swifter
import pandas as pd
import argparse
from scscore.scscore.standalone_model_numpy import get_model

if __name__ == '__main__':
	
    parser = argparse.ArgumentParser(description='Calculate SCscore')
    
    parser.add_argument('-smiles', metavar='QUERY', type=str,
                        help='input query files')
    
    args = parser.parse_args()

    model = get_model("full_reaxys_model_1024bool")
    print(model)

    data = pd.read_csv(args.smiles, sep=" ", header=None)
    data.columns = ["Smiles", "Mol"]
    data = data.dropna()

    data["SCscore"] = data["Smiles"].swifter.apply(lambda x: model.get_score_from_smi(x)[1])
    data.to_csv(args.smiles.split(".")[0] + "_SCscore.csv", index=False)
