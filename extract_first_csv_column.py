import pandas as pd
df = pd.read_csv('samples_final_true.csv', delimiter=',')
first_column = df[[df.columns[0]]]
first_column.to_csv('final_true_names.csv', index=False)
