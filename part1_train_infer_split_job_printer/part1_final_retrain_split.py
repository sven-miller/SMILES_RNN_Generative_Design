import os
import glob

# Define the input directory where your queries are located
input_directory = "/home/millers7/projects/NP_templates/"
confs_directory = "/home/millers7/projects/Taxol/10_confs/ZINC/omega_fastrocs_library/"

# Define the submit template
submit_template = ""

# Get a list of file paths in the input directory
input_files = glob.glob(os.path.join(input_directory, '*'))

# Create a job file for each input file
for i, input_file in enumerate(input_files):
    input_file_name = os.path.basename(input_file)
    job_name = os.path.splitext(input_file_name)[0]
    job_file_name = f"train_infer_split_{job_name}.sb"
    job_file_content = submit_template
    
    # Define the output name
    output_name = os.path.splitext(input_file_name)[0]
        
    # Define the command template with input and output paths
    command_template = f"python /home/millers7/projects/RNNGenerator/train.py -i /home/millers7/projects/{output_name}/round_1_update/ --logdir /home/millers7/projects/{output_name}/round_1_update/ -b 1024 -e 10 --ct --maxlen 150 >> /home/millers7/projects/{output_name}/round_1_update/train.log && python /home/millers7/projects/RNNGenerator/infer.py -i /home/millers7/projects/{output_name}/round_1_update/ --logdir /home/millers7/projects/{output_name}/round_1_update/ -n 5000000 --batch_size 10000 -vr -o /home/millers7/projects/{output_name}/round_1_update/samples.smi --maxlen 150 >> /home/millers7/projects/{output_name}/round_1_update/infer.log && mkdir /home/millers7/projects/{output_name}/round_1_update/omega/ && python /home/millers7/projects/rnn_scripts/openeye_job_splitter.py -smiles /home/millers7/projects/{output_name}/round_1_update/samples.smi -n_batches 128 -prefix  /home/millers7/projects/{output_name}/round_1_update/omega/"

    command = command_template
    job_file_content += command + "\n"

    # Write the job file content to a file
    with open(job_file_name, "w") as job_file:
        job_file.write(job_file_content)

    print(f"Created job file: {job_file_name}")

