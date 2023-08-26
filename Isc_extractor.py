import os

# Specify the directory path
directory_path = "min_output"

# Create a list to hold the filename-value pairs
filename_value_pairs = []

# Iterate through .pdb files in the directory
for filename in os.listdir(directory_path):
    if filename.endswith(".pdb"):
        file_path = os.path.join(directory_path, filename)
        with open(file_path, 'r') as file:
            lines = file.readlines()
            for line in lines:
                if "# Interaction energy:" in line:
                    filename_value_pairs.append(f"{filename}: {line.strip()}")

# Write the filename-value pairs to a text file
output_file_path = "min_out_scores.txt"
with open(output_file_path, 'w') as output_file:
    for value in filename_value_pairs:
        output_file.write(f"{value}\n")

print("Process completed. Output saved to", output_file_path)

