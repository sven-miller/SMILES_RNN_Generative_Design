import os
import glob

# Define the input directory where your queries are located
input_directory = "<PATH>/<TARGET>"
confs_directory = "<PATH>/ROUND_x/omega/"

# Define the submit template
submit_template = """#!/bin/bash
#SBATCH --job-name="part4"
#SBATCH --output="parse_select_convert.%j.out"
#SBATCH --partition=shared
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --mem=8G 
#SBATCH --account=<ACCOUNT>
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

export OE_LICENSE=<PATH>/oe_license.txt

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
    command_template1 = f"python ~/Generative_modeling/rnn_scripts/fastrocs_parser.py -alignments <PATH>/{output_name}/ROUND_x/rocs/*__oeomega.csv -output <PATH>/{output_name}/ROUND_x/samples_3D.csv"
    command_template2 = f"python ~/Generative_modeling/rnn_scripts/calc_scscore.py -smiles <PATH>/{output_name}/ROUND_x/samples.smi"

    command_template3 = f"python ~/Generative_modeling/rnn_scripts/calc_qed.py -smiles <PATH>/{output_name}/ROUND_x/samples.smi"


    command_template4 = f"python ~/Generative_modeling/rnn_scripts/dominated_selection_3_criteria.py -input_smi <PATH>/{output_name}/ROUND_x/samples.smi -input_3D <PATH>/{output_name}/ROUND_x/samples_3D.csv -input_QED <PATH>/{output_name}/ROUND_x/samples_QED.csv -input_SCscore <PATH>/{output_name}/ROUND_x/samples_SCscore.csv -output_csv <PATH>/{output_name}/ROUND_x/samples_final_no2D.csv -output_smi <PATH>/{output_name}/ROUND_x/samples_final_no2D.smi"
    command_template5 = f"mkdir <PATH>/{output_name}/ROUND_x+1"
    command_template6 = f"cp <PATH>/{output_name}/ROUND_x/autosave.model.pt <PATH>/{output_name}/ROUND_x+1/. && cp <PATH>/{output_name}/ROUND_x/vocab.txt <PATH>/{output_name}/ROUND_x+1/. && cp <PATH>/{output_name}/ROUND_x/samples_final_no2D.smi <PATH>/{output_name}/ROUND_x+1/train.smi"
    command_template7 = f"python <PATH>/RNNGenerator/model/vocab.py -i <PATH>/{output_name}/ROUND_x+1/train.smi -o <PATH>/{output_name}/ROUND_x+1/ --maxlen 318 --permute_smiles 5 -p 8"


    command = command_template1 +"\n" + command_template2 + "\n" + command_template3 + "\n" + command_template4 + "\n" + command_template5 + "\n" + command_template6 + "\n" + command_template7
    job_file_content += command + "\n"

    # Write the job file content to a file
    with open(job_file_name, "w") as job_file:
        job_file.write(job_file_content)

    print(f"Created job file: {job_file_name}")

