import os
import glob

# Define the input directory where your queries are located
input_directory = "/home/millers7/projects/NP_templates/"

# Define the submit template
submit_template = """#!/bin/bash
#SBATCH --job-name="part2"
#SBATCH --output="omega_round_2.%j.%N.out"
#SBATCH --partition=shared
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --mem=1G 
#SBATCH --account=was136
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

# Create an empty list to store job names
job_names = []

# Iterate over each input file
for i, input_file in enumerate(input_files):
    input_file_name = os.path.basename(input_file)
    job_name = os.path.splitext(input_file_name)[0]
    job_names.append(job_name)

# Create a job file for each combination of input file and confs file
for job_name in job_names:
    confs_directory = f"/home/millers7/projects/{job_name}/round_2/omega/"
    confs_files = glob.glob(os.path.join(confs_directory, '*.smi'))

    for i, confs_file in enumerate(confs_files):
        confs_file_name = os.path.basename(confs_file)
        
        # Define the output names based on input and confs file names
        smiles_name = os.path.splitext(confs_file_name)[0] + ".smi"
        tautomer_output_name = os.path.splitext(confs_file_name)[0] + "__tautomer.smi"
        fixpka_output_name = os.path.splitext(confs_file_name)[0] + "__fixpka.smi"
        omega_output_name = os.path.splitext(confs_file_name)[0] + "__oeomega.oeb"
        prefix_name = os.path.splitext(confs_file_name)[0]
        rpt_name = os.path.splitext(confs_file_name)[0] + "_rpt.csv"
        log_name = os.path.splitext(confs_file_name)[0] + "_log.txt"

        # Define the job file name
        job_file_name = f"{job_name}_omega_job_{i + 1}.sb"

        # Define the command template with input and output paths
        command_template1 = f"python /home/millers7/scripts/getreasonabletautomers.py /home/millers7/projects/{job_name}/round_2/omega/{smiles_name} /home/millers7/projects/{job_name}/round_2/omega/{tautomer_output_name}"
        command_template2 = f"python /home/millers7/scripts/setreasonablechargestate.py /home/millers7/projects/{job_name}/round_2/omega/{tautomer_output_name} /home/millers7/projects/{job_name}/round_2/omega/{fixpka_output_name}"
        command_template3 = f"/home/millers7/projects/openeye/bin/oeomega fastrocs -in /home/millers7/projects/{job_name}/round_2/omega/{fixpka_output_name} -out /scratch/millers7/job_${{SLURM_JOBID}}/{omega_output_name} -prefix /scratch/millers7/job_${{SLURM_JOBID}}/{prefix_name} -commentEnergy -warts -maxconfs 10 -flipper true -flipper_warts true -flipper_maxcenters 3 && cp /scratch/millers7/job_${{SLURM_JOBID}}/{omega_output_name} /home/millers7/projects/{job_name}/round_2/omega/{omega_output_name} && cp /scratch/millers7/job_${{SLURM_JOBID}}/{rpt_name} /home/millers7/projects/{job_name}/round_2/omega/{rpt_name} && cp /scratch/millers7/job_${{SLURM_JOBID}}/{log_name} /home/millers7/projects/{job_name}/round_2/omega/{log_name}"
        
        # Create the job file content
        job_file_content = submit_template + "\n" + command_template1 + "\n" + command_template2 + "\n" + command_template3

        # Write the job file content to a file
        with open(job_file_name, "w") as job_file:
            job_file.write(job_file_content)

        print(f"Created job file: {job_file_name}")

