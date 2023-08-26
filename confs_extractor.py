import argparse
from openeye import oechem
import pandas as pd 

def extract_mols(batch, mols, output_prefix):

	ifs = oechem.oemolistream()
	ifs.open(batch)

	for mol in ifs.GetOEMols():
		title = mol.GetTitle()
		if title in mols:
			ofs = oechem.oemolostream()
			ofs.open(output_prefix + "/" + title + ".mol2")
			oechem.OEWriteMolecule(ofs, mol)


if __name__ == '__main__':
	
	parser = argparse.ArgumentParser()
	parser.add_argument("-csv")
	parser.add_argument("-oeb-gz-dir")
	parser.add_argument("-outdir")

	args = parser.parse_args()

	data=pd.read_csv(args.csv)
	data=data.groupby(['Template','Batch'])['MolConf'].apply(list).reset_index()

	for template,batch,compounds in data.values.tolist():
		fname = template + "__" + batch + ".oeb.gz"
		extract_mols(args.oeb_gz_dir + "/" + fname, compounds, args.outdir)	

