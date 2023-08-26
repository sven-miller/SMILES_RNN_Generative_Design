#!/bin/bash
#SBATCH --job-name="ZINC"
#SBATCH --output="ZINC.%j.out"
#SBATCH --partition=gpu
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=10
#SBATCH --mem=96Gb 
#SBATCH --account=was136
#SBATCH --export=ALL
#SBATCH --gpus=1
#SBATCH -t 48:00:00

PREV=ZINC; for CURR in Kinase_CDK_{0011..0011}; do

    # 3D
    python rnn_scripts/openeye_runner.py -smiles ${PREV}/samples.smi -n_bathches 64 -prefix ${PREV}/omega/
    python rnn_scripts/fastrocs_parser.py -alignments ${PREV}/omega/*__*.csv -output ${PREV}/samples_3D.csv
    # QED
    python rnn_scripts/calc_qed.py -smiles ${PREV}/samples.smi
    # SCscore
    python rnn_scripts/calc_scscore.py -smiles ${PREV}/samples.smi
    # Selection
    python rnn_scripts/dominated_selection.py -input_smi ${PREV}/samples.smi -input_2D ${PREV}/samples_2D.csv -input_3D ${PREV}/samples_3D.csv -input_QED ${PREV}/samples_QED.csv -input_SCscore ${PREV}/samples_SCscore.csv -output_csv ${PREV}/samples_final.csv -output_smi ${PREV}/samples_final.smi

done

