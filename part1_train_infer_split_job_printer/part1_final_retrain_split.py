import os
import glob

# Define the input directory where your queries are located
input_directory = "<PATH>/templates/"
confs_directory = "<PATH>/<TARGET>/<ROUND_x>/omega/"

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
    command_template = f"python <PATH>/RNNGenerator/train.py -i <PATH>/{output_name}/<ROUND_x>/ --logdir //<PATH>/{output_name}/<ROUND_x>/ -b 1024 -e 10 --ct --maxlen 150 >> <PATH>/{output_name}/<ROUND_x>/train.log && python <PATH>/RNNGenerator/infer.py -i <PATH>/{output_name}/<ROUND_x>/ --logdir <PATH>/{output_name}/<ROUND_x>/ -n 5000000 --batch_size 10000 -vr -o <PATH>/{output_name}/<ROUND_x>/samples.smi --maxlen 150 >> <PATH>/{output_name}/<ROUND_x>/infer.log && mkdir <PATH>/{output_name}/<ROUND_x>/omega/ && python <PATH>/rnn_scripts/openeye_job_splitter.py -smiles /<PATH>//{output_name}/<ROUND_x>/samples.smi -n_batches 128 -prefix  <PATH>/{output_name}/<ROUND_x>/omega/"

    command = command_template
    job_file_content += command + "\n"

    # Write the job file content to a file
    with open(job_file_name, "w") as job_file:
        job_file.write(job_file_content)

    print(f"Created job file: {job_file_name}")

