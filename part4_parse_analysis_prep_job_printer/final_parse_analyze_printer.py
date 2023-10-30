import os
import glob

# Define the input directory where your queries are located
input_directory = "/home/millers7/projects/NP_templates/"
confs_directory = "/home/millers7/projects/Taxol/10_confs/ZINC/omega_fastrocs_library/"

# Define the submit template
submit_template = """#!/bin/bash
#SBATCH --job-name="part4"
#SBATCH --output="parse_select_convert.%j.out"
#SBATCH --partition=shared
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --mem=8G 
#SBATCH --account=was138
#SBATCH --export=ALL
#SBATCH -t 12:00:00

#  Environment
module purge
module load slurm
module load cpu/0.15.4 gcc/10.2.0
module load anaconda3/2020.11
echo "Checking conda location..."
which conda

. $ANACONDA3HOME/etc/profile.d/conda.sh
conda deactivate
conda activate RNN

export OE_LICENSE=/home/tjagraham/software/openeye_lic/oe_license.txt

# Start of job commands
"""

# Get a list of file paths in the input directory
input_files = glob.glob(os.path.join(input_directory, '*'))

# Create a job file for each input file
for i, input_file in enumerate(input_files):
    input_file_name = os.path.basename(input_file)
    job_name = os.path.splitext(input_file_name)[0]
    job_file_name = f"parse_select_convert_{job_name}.sb"
    job_file_content = submit_template + "\n"
    
    # Define the output name
    output_name = os.path.splitext(input_file_name)[0]

    # Define the command template with input and output paths
    command_template1 = f"python /home/millers7/projects/rnn_scripts/fastrocs_parser.py -alignments /home/millers7/projects/{output_name}/round_1_update/rocs/*__oeomega.csv -output /home/millers7/projects/{output_name}/round_1_update/samples_3D.csv"
    command_template2 = f"python /home/millers7/projects/rnn_scripts/calc_scscore.py -smiles /home/millers7/projects/{output_name}/round_1_update/samples.smi"

    command_template3 = f"python /home/millers7/projects/rnn_scripts/calc_qed.py -smiles /home/millers7/projects/{output_name}/round_1_update/samples.smi"


    command_template4 = f"python /home/millers7/projects/rnn_scripts/dominated_selection_3_criteria.py -input_smi /home/millers7/projects/{output_name}/round_1_update/samples.smi -input_3D /home/millers7/projects/{output_name}/round_1_update/samples_3D.csv -input_QED /home/millers7/projects/{output_name}/round_1_update/samples_QED.csv -input_SCscore /home/millers7/projects/{output_name}/round_1_update/samples_SCscore.csv -output_csv /home/millers7/projects/{output_name}/round_1_update/samples_final_no2D.csv -output_smi /home/millers7/projects/{output_name}/round_1_update/samples_final_no2D.smi"
    command_template5 = f"mkdir /home/millers7/projects/{output_name}/round_2"
    command_template6 = f"cp /home/millers7/projects/{output_name}/round_1_update/autosave.model.pt /home/millers7/projects/{output_name}/round_2/. && cp /home/millers7/projects/{output_name}/round_1_update/vocab.txt /home/millers7/projects/{output_name}/round_2/. && cp /home/millers7/projects/{output_name}/round_1_update/samples_final_no2D.smi /home/millers7/projects/{output_name}/round_2/train.smi"
    command_template7 = f"python /home/millers7/projects/RNNGenerator/model/vocab.py -i /home/millers7/projects/{output_name}/round_2/train.smi -o /home/millers7/projects/{output_name}/round_2/ --maxlen 318 --permute_smiles 5 -p 8"


    command = command_template1 +"\n" + command_template2 + "\n" + command_template3 + "\n" + command_template4 + "\n" + command_template5 + "\n" + command_template6 + "\n" + command_template7
    job_file_content += command + "\n"

    # Write the job file content to a file
    with open(job_file_name, "w") as job_file:
        job_file.write(job_file_content)

    print(f"Created job file: {job_file_name}")

