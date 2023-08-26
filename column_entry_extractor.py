import csv

# Replace these with actual file paths
csv_file_path = 'samples_final_true.csv'
output_file_path = 'final_confs.txt'

# Replace 'desired_column_name' with the name of the column you want to extract
desired_column_name = 'MolConf'

with open(csv_file_path, 'r', newline='', encoding='utf-8') as csv_file, open(output_file_path, 'w', encoding='utf-8') as output_file:
    csv_reader = csv.DictReader(csv_file)
    
    for row in csv_reader:
        if desired_column_name in row:
            output_file.write(row[desired_column_name] + '\n')

print(f"{desired_column_name} column has been extracted to {output_file_path}")

