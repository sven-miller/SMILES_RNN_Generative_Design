from rdkit import Chem
from rdkit import DataStructs
from rdkit.Chem import rdFMCS
from rdkit.Chem import AllChem
from rdkit.Chem import Lipinski
from rdkit.Chem import Descriptors
from rdkit.Chem import QED
from rdkit.Chem import Crippen

import multiprocessing

from scscore.scscore.standalone_model_numpy import calc_scscore

def calculate_MCS_tanimoto(mol1, mol2):

    mol1_num_atoms = mol1.GetNumAtoms()
    mol2_num_atoms = mol2.GetNumAtoms()

    mcs = rdFMCS.FindMCS([mol1, mol2], atomCompare=rdFMCS.AtomCompare.CompareElements, bondCompare=rdFMCS.BondCompare.CompareOrder)
    mcs_num_atoms = mcs.numAtoms

    return round(mcs_num_atoms / (mol1_num_atoms + mol2_num_atoms - mcs_num_atoms), 2)


def calculate_fp_tanimoto(mol1, mol2):

    fp1 = AllChem.GetMorganFingerprintAsBitVect(mol1, 3, nBits=2048)
    fp2 = AllChem.GetMorganFingerprintAsBitVect(mol2, 3, nBits=2048)

    similarity = DataStructs.TanimotoSimilarity(fp1, fp2)

    return similarity


def check_chem_rules(mol, rules):

    for r in rules:
        if mol.HasSubstructMatch(r):
            return False

    return True


def check_mcfs(mols):

    mcfs = {"MCF1" :"[#6]=&!@[#6]-[#6]#[#7]",
            "MCF2" :"[#6]=&!@[#6]-[#16](=[#8])=[#8]",
            "MCF3" :"[#6]=&!@[#6&!H0]-&!@[#6](=[#8])-&!@[#7]",
            "MCF4" :"[H]C([H])([#6])[F,Cl,Br,I]",
            "MCF5" :"[#6]1-[#8]-[#6]-1",
            "MCF6" :"[#6]-[#7]=[#6]=[#8]",
            "MCF7" :"[#6&!H0]=[#8]",
            "MCF8" :"[#6](=&!@[#7&!H0])-&!@[#6,#7,#8,#16]",
            "MCF9" :"[#6]1-[#7]-[#6]-1",
            "MCF10":"[#6]~&!@[#7]~&!@[#7]~&!@[#6]",
            "MCF11":"[#7]=&!@[#7]",
            "MCF12":"[H][#6]-1=[#6]([H])-[#6]=[#6](-*)-[#8]-1",
            "MCF13":"[H][#6]-1=[#6]([H])-[#6]=[#6](-*)-[#16]-1",
            "MCF14":"[#17,#35,#53]-c(:*):[!#1!#6]:*",
            "MCF15":"[H][#7]([H])-[#6]-1=[#6]-[#6]=[#6]-[#6]=[#6]-1",
            "MCF16":"[#16]~[#16]",
            "MCF17":"[#7]~&!@[#7]~&!@[#7]",
            "MCF18":"[#7]-&!@[#6&!H0&!H1]-&!@[#7]",
            "MCF19":"[#6&!H0](-&!@[#8])-&!@[#8]",
            "MCF20":"[#35].[#35].[#35]",
            "MCF21":"[#17].[#17].[#17].[#17]",
            "MCF22":"[#9].[#9].[#9].[#9].[#9].[#9].[#9]"}

    mcfs = [Chem.MolFromSmarts(v) for k,v in mcfs.items()]

    with multiprocessing.Pool(8) as pool:
        statuses = pool.starmap(check_chem_rules, [(m, mcfs) for m in mols])

        return statuses

def check_druglikeness(mol):

    num_atoms  = Lipinski.HeavyAtomCount(mol)
    num_hbd    = Lipinski.NumHDonors(mol)
    num_hba    = Lipinski.NumHAcceptors(mol)
    mol_weight = Descriptors.MolWt(mol)
    mol_qed    = QED.qed(mol)
    mol_logp   = Crippen.MolLogP(mol)


if __name__ == '__main__':

    m = Chem.MolFromSmiles("CCCC")
    check_druglikeness(m)
        
    # print(check_mcfs([Chem.MolFromSmiles("CCCC"), Chem.MolFromSmiles("CC")]))
    # print(calc_scscore(["CC", "CCC"], model_name="full_reaxys_model_1024bool"))

