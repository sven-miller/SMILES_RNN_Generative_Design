import glob

files=glob.glob("ZINC/final_confs/*.mol2")


with open("local_minimize_cmds_2", "w") as fwr:

        for f in files:
                params_name=f.split(".mol2")[0] + ".params"
                protein_name= "1jff.pdb"
                output = "ZINC/min_out_cofactors/mini_" + f.split("/")[-1].split(".mol2")[0] + "__" + protein_name.split("/")[-1]
                cmd= f"/home/johnk/miniconda3/bin/python minimizer/minimizer.py -ligand-mol2 {f} -protein-pdb {protein_name} -flexible-radii 10 -minimized-output {output}"

                fwr.write(cmd + "\n")


        fwr.close()


