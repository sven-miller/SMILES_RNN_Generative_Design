def read_file(file_path):
    with open(file_path, 'r') as file:
        lines = file.readlines()
        return [line.strip() for line in lines]

def find_partial_matches(file1_path, file2_path):
    files1 = read_file(file1_path)
    files2 = read_file(file2_path)
    
    partial_matches = []

    for file1 in files1:
        for file2 in files2:
            if file1 in file2 or file2 in file1:
                partial_matches.append((file1, file2))

    return partial_matches

def save_to_file(matches_list, output_filename):
    with open(output_filename, 'w') as f:
        for match in matches_list:
            f.write(f"{match[0]} - {match[1]}\n")

# Replace 'file1.txt', 'file2.txt', and 'output_file.txt' with the appropriate file paths and output filename
file1_path = 'final_true_names.txt'
file2_path = 'confs_true_list_2.txt'
output_filename = 'comp_match.txt'

partial_matches = find_partial_matches(file1_path, file2_path)

save_to_file(partial_matches, output_filename)

print(f"Partial matches saved to '{output_filename}'.")

