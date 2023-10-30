import argparse
import pandas as pd

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("-input_smi")
    parser.add_argument("-input_3D")
    parser.add_argument("-input_QED")
    parser.add_argument("-input_SCscore")
    parser.add_argument("-output_csv")
    parser.add_argument("-output_smi")


    args = parser.parse_args()

    samples = pd.read_csv(args.input_smi, header=None, sep=" ")
    samples.columns = ["Smiles", "Mol"]

    samples_3D = pd.read_csv(args.input_3D)[["Mol", "TanimotoCombo", "MolConf"]]
    samples_QED = pd.read_csv(args.input_QED)[["Mol", "QED"]]
    samples_SCscore = pd.read_csv(args.input_SCscore)[["Mol", "SCscore"]]

    data = samples_3D.merge(samples_QED, on="Mol") \
                     .merge(samples_SCscore, on="Mol")


    # change direction of SCscore (lower is more complex)
    data["SCscore"] = data["SCscore"].apply(lambda x: -x + 6)

    props = ["SCscore", "QED", "TanimotoCombo"]

    data["Rank"] = (data[props] >= data[props].median()).sum(axis=1) == len(props) # can change props to 2 or 3
    data.to_csv(args.output_csv, index=False)

    samples[samples["Mol"].isin(data.query("Rank == True")["Mol"])].to_csv(args.output_smi, sep=" ", index=False, header=False)




