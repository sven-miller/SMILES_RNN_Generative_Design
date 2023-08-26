import os

# Specify the directory path
directory_path = "ZINC/min_output/"

# Create a list to hold the filename-value pairs
filename_value_pairs = []

# Iterate through files in the directory
for filename in os.listdir(directory_path):
    if filename.endswith(".pdb"):  # Adjust the file extension if needed
        file_path = os.path.join(directory_path, filename)
        
        # Extract lines beginning with "I_sc"
        with open(file_path, 'r') as file:
            lines = file.readlines()
            i_sc_lines = [line.strip() for line in lines if line.startswith("# Interaction energy:")]
            if i_sc_lines:
                filename_value_pairs.extend([(filename, line) for line in i_sc_lines])

# Write the filename-value pairs to a text file
output_file_path = "min_scores.txt"
with open(output_file_path, 'w') as output_file:
    for filename, value in filename_value_pairs:
        output_file.write(f"{filename}: {value}\n")

print("Process completed. Output saved to", output_file_path)

