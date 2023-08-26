import argparse
import pandas as pd
from openeye import oechem
from openeye import oefastrocs


def get_fastrocs(query, dbase, moldb, opts):

    scores = []
    aligned_mols = []

    for score in dbase.GetSortedScores(query, opts):

        tanimoto_shape = score.GetShapeTanimoto()
        tanimoto_color = score.GetColorTanimoto()
        tanimoto_combo = score.GetTanimotoCombo()

        dbmol = oechem.OEMol()
        dbmolidx = score.GetMolIdx()
        moldb.GetMolecule(dbmol, dbmolidx)

        mol = oechem.OEGraphMol(dbmol.GetConf(oechem.OEHasConfIdx(score.GetConfIdx())))
        score.Transform(mol)

        title = mol.GetTitle()

        scores.append([title, tanimoto_shape, tanimoto_color, tanimoto_combo])
        aligned_mols.append(mol)

    return scores, aligned_mols


def read_query(qname):

    ifs = oechem.oemolistream()
    ifs.open(qname)

    query = oechem.OEGraphMol()
    oechem.OEReadMolecule(ifs, query)

    return query

def write_mols(mols, output_fname):

    ofs = oechem.oemolostream()
    ofs.open(output_fname)

    for mol in mols:
        oechem.OEWriteMolecule(ofs, mol)


if __name__ == "__main__":
    
    parser = argparse.ArgumentParser(description='Align conformers using FastROCS')
    
    parser.add_argument('-queries', metavar='QUERY', type=str, nargs='+',
                        help='input query files')
    
    parser.add_argument('-database', metavar='DB', type=str,
                        help='input database file')

    parser.add_argument('-prefix', type=str,
                        help='output directory for alignments')
    
    parser.add_argument('-max_confs', type=int, default=1,
                        help='maximum number of conformers to use for each molecule')
        
    args = parser.parse_args()


    database_name = args.database.split("/")[-1].split(".")[0]

    opts = oefastrocs.OEShapeDatabaseOptions()
    opts.ClearCutoff()
    opts.SetMaxConfs(args.max_confs)

    ifs = oechem.oemolistream()
    ifs.open(args.database)

    dbase = oefastrocs.OEShapeDatabase()
    moldb = oechem.OEMolDatabase()
    moldb.Open(ifs)
    dbase.Open(moldb)

    for query in args.queries:
        query_name = query.split("/")[-1].split(".")[0]
        query_mol = read_query(query)

        scores, alns = get_fastrocs(query_mol, dbase, moldb, opts)

        scores = pd.DataFrame(scores, columns=["Mol", "TanimotoShape", "TanimotoColor", "TanimotoCombo"])
        scores.to_csv(f"{args.prefix}/{query_name}__{database_name}.csv", index=False)

        write_mols(alns, f"{args.prefix}/{query_name}__{database_name}.oeb.gz")
        
