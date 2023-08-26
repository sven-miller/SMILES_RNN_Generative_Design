import os
import glob

# Specify the directory path
directory_path = "ZINC/min_output/"

# Create a list to hold the filename-value pairs
filename_value_pairs = []

# Iterate through .txt files in the directory
txt_files = glob.glob(os.path.join(directory_path, "*.pdb"))
for file_path in txt_files:
    with open(file_path, 'r') as file:
        lines = file.readlines()
        i_sc_lines = [line.strip() for line in lines if line.startswith("# Interaction energy:")]
        if i_sc_lines:
            filename = os.path.basename(file_path)
            filename_value_pairs.extend([(filename, line) for line in i_sc_lines])

# Write the filename-value pairs to a text file
output_file_path = "min_scores_2.txt"
with open(output_file_path, 'w') as output_file:
    for filename, value in filename_value_pairs:
        output_file.write(f"{filename}: {value}\n")

print("Process completed. Output saved to", output_file_path)

