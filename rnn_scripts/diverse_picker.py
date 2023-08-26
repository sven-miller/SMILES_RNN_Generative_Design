import argparse
from rdkit import Chem
from rdkit import SimDivFilters
from rdkit.Chem import rdMolDescriptors
from tqdm import tqdm
from multiprocessing import Pool

# Define function to load compound from SMILES and return index with compound
def process_smiles(i_smiles):

    i, smiles = i_smiles

    try:
        mol = Chem.MolFromSmiles(smiles)
        fp = rdMolDescriptors.GetMorganFingerprintAsBitVect(mol, 2)
        return (i, fp)

    except:

        return (i, None)



if __name__ == '__main__':
    

    # Set up argument parser
    parser = argparse.ArgumentParser(description='Select a diverse set of compounds using MaxMinPicker')
    parser.add_argument('input_file', type=str, help='path to input file containing compound SMILES')
    parser.add_argument('output_file', type=str, help='path to output file for diverse set of SMILES')
    parser.add_argument('--num_picks', type=int, default=100, help='number of diverse compounds to pick')
    parser.add_argument('--num_processes', type=int, default=1, help='number of processes to use for loading compounds')

    # Parse arguments
    args = parser.parse_args()

    # Load compounds from input file
    with open(args.input_file, "r") as fr:
        compound_smiles_list = fr.read().split("\n")

    # Load your compounds into a list of RDKit molecules
    with Pool(args.num_processes) as pool:

        fps_with_ids = tqdm(pool.imap(process_smiles, enumerate(compound_smiles_list)), total=len(compound_smiles_list), desc='Processing compounds')
        fps_with_ids = [(i,fp) for i, fp in fps_with_ids if fp is not None]
        ids, fps = list(zip(*fps_with_ids))

    # Determine the number of compounds to pick
    num_picks = min(args.num_picks, len(compound_smiles_list))

    # Use MaxMinPicker to select a diverse subset of compounds
    max_min_picker = SimDivFilters.MaxMinPicker()
    diverse_set = max_min_picker.LazyBitVectorPick(fps, len(fps), num_picks, seed=-1)
    
    # Convert the diverse set of molecules back into SMILES format
    diverse_smiles = [compound_smiles_list[ids[i]] for i in diverse_set]
    diverse_smiles = "\n".join(diverse_smiles)

    # Write diverse set to output file
    with open(args.output_file, "w") as fwr:
        fwr.write(diverse_smiles)
