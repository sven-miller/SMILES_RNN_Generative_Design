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


def get_omega_cmds(files):

    cmds = []

    ncmds_per_gpu = len(files) / 4

    for i, f in enumerate(files):
        prefix = f.split(".")[0]
        gpu_id = int(i / ncmds_per_gpu)
        cmd = f"CUDA_VISIBLE_DEVICES={gpu_id} /home/millers7/projects/openeye/bin/omega2 -in {f} -out {prefix}.oez -prefix {prefix} -commentEnergy -warts -maxconfs 10 -flipper true -flipper_warts true -useGPU true -flipper_maxcenters 3"
        cmds += [cmd]

    return cmds

def get_fastrocs_cmds(templates, conformers):

    cmds = []

    ncmds_per_gpu = len(conformers) / 4

    for i, c in enumerate(conformers):
        prefix = c[:c.rfind("/")+1]
        gpu_id = int(i / ncmds_per_gpu)

        cmd = f"CUDA_VISIBLE_DEVICES={gpu_id} python /expanse/lustre/projects/was136/johnk/RNN/rnn_scripts/fastrocs.py -queries {templates} -database {c} -prefix {prefix}"
        cmds += [cmd]
    
    return cmds


if __name__ == '__main__':

    parser = argparse.ArgumentParser()
    
    parser.add_argument('-smiles')
    parser.add_argument('-n_batches', type=int, default=64)
    parser.add_argument('-prefix')

    args = parser.parse_args()

    files = split_file(args.smiles, args.n_batches, args.prefix)

#Introduced 'new_prefix' to have fastROCS template update with name in 'prefix' path from omega command - hard coded for taking name from -3 position, must match case in 'new_prefix' variable

    with multiprocessing.Pool(64) as pool:
        omega_cmds = get_omega_cmds(files)
        prefix = args.prefix.split('/')
        new_prefix = f"/home/millers7/projects/NP_templates/{prefix[-3]}.mol2"

        rocs_cmds = get_fastrocs_cmds(new_prefix, [f.replace(".smi", ".oez") for f in files])

        pool.map(run_process, omega_cmds)
        pool.map(run_process, rocs_cmds)


