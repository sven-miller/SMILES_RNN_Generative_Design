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
#SBATCH -t 12:00:00

# training
#python RNNGenerator/model/vocab.py -i Kinase_CDK_0000/train.smi -o Kinase_CDK_0000/ --maxlen 150 --permute_smiles 100 -p 64
#python RNNGenerator/train.py -i Kinase_CDK_0000/ --logdir Kinase_CDK_0000/ -b 512 -e 5 --maxlen 150 --ct >> Kinase_CDK_0000/log.txt
#python RNNGenerator/infer.py -i Kinase_CDK_0000/ --logdir Kinase_CDK_0000/ -n 1000000 --batch_size 10000 -vr -o Kinase_CDK_0000/samples.smi --maxlen 150 >> Kinase_CDK_0000/infer.log
# 2D
#python rnn_scripts/2d_fp.py -database Kinase_CDK_0000/samples.smi -queries KLIFS_DFGin_aCin_CDK2_inhibitors_unique/*smi
# 3D
python rnn_scripts/openeye_runner.py -smiles Kinase_CDK_0000/samples.smi -n_bathches 64 -prefix Kinase_CDK_0000/omega/
python rnn_scripts/fastrocs_parser.py -alignments Kinase_CDK_0000/omega/*__*.csv -output Kinase_CDK_0000/samples_3D.csv
# QED
#python rnn_scripts/calc_qed.py -smiles Kinase_CDK_0000/samples.smi
# SCscore
#python rnn_scripts/calc_scscore.py -smiles Kinase_CDK_0000/samples.smi
# Selection
python rnn_scripts/dominated_selection.py -input_smi Kinase_CDK_0000/samples.smi -input_2D Kinase_CDK_0000/samples_2D.csv -input_3D Kinase_CDK_0000/samples_3D.csv -input_QED Kinase_CDK_0000/samples_QED.csv -input_SCscore Kinase_CDK_0000/samples_SCscore.csv -output_csv Kinase_CDK_0000/samples_final.csv -output_smi Kinase_CDK_0000/samples_final.smi
# Prepare next round
cp Kinase_CDK_0000/samples_final.smi Kinase_CDK_0001/train.smi
cp Kinase_CDK_0000/autosave.model.pt Kinase_CDK_0001/
cp Kinase_CDK_0000/vocab.txt Kinase_CDK_0001/
