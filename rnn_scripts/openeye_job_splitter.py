import os
import glob
import numpy as np
import multiprocessing
import argparse

def run_process(arg):
    os.system(arg)    


def split_file(file, n_batches, prefix):

    os.system(f"mkdir -p {prefix}/")

    output_files = []

    with open(file, "r") as fr:
        fr = fr.read().split("\n")
        fr = [r for r in fr if r != ""]

        for i, b in enumerate(np.array_split(fr, n_batches)):

            if b.shape[0] == 0:
                continue

            index = '{:04d}'.format(i)

            batch_fname = f"{prefix}/{os.path.basename(file).split('.')[0]}_{index}.smi"
            output_files += [batch_fname]

            with open(batch_fname, "w") as fwr:
                fwr.write("\n".join(b))
                fwr.close()

    return output_files



if __name__ == '__main__':

    parser = argparse.ArgumentParser()
    
    parser.add_argument('-smiles')
    parser.add_argument('-n_batches', type=int, default=64)
    parser.add_argument('-prefix')

    args = parser.parse_args()

    files = split_file(args.smiles, args.n_batches, args.prefix)
