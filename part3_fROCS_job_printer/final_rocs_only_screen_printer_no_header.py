import os
import glob

# Define the input directory where your queries are located
input_directory = "/home/millers7/projects/NP_templates/"

# Define the submit template
submit_template = ""

# Get a list of file paths in the input directory
input_files = glob.glob(os.path.join(input_directory, '*'))
#confs_files = glob.glob(os.path.join(confs_directory, '*'))


# Create a job file for each input file
for i, input_file in enumerate(input_files):
    input_file_name = os.path.basename(input_file)
    job_name= os.path.splitext(os.path.basename(input_file_name))[0]
    job_file_name = f"rocs_{job_name}.sb"
    command_template1 = f"mkdir /home/millers7/projects/{job_name}/round_2/rocs"
    job_file_content = submit_template + command_template1 + "\n" 

    # Filter confs_files to include only .oeb files
    confs_directory = f"/home/millers7/projects/{job_name}/round_2/omega/"
    confs_files = glob.glob(os.path.join(confs_directory, '*'))
    oeb_files = [confs_file for confs_file in confs_files if confs_file.endswith('.oeb')]

    # Generate commands pairing the input file with all files from confs_directory
    for confs_file in oeb_files:
        confs_file_name = os.path.basename(confs_file)
       # output_name = f"{input_file_name}_{confs_file_name}_output"
        output_name = os.path.splitext(os.path.basename(input_file_name))[0]
        
        # Define the command template with input and output paths
        command_template2 = f"python /home/millers7/projects/rnn_scripts/fastrocs.py -queries {input_file} -database {confs_file} -prefix /home/millers7/projects/{output_name}/round_2/rocs"


        command = command_template2 
        job_file_content += command + "\n"

    # Write the job file content to a file
    with open(job_file_name, "w") as job_file:
        job_file.write(job_file_content)

    print(f"Created job file: {job_file_name}")

