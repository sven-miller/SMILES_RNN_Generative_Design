# Generative_modeling
RNNGenerator is cloned from https://github.com/aclyde11/RNNGenerator

Check this:  Allocation.access-ci.org
Path: /expanse/lustre/projects/was136/millers7/
Create a link: $ln -s [path] [name] #creates link to other directory

-Install conda
-install pytorch (make sure to source ~/.bashrc)
$conda install pytorch torchvision torchaudio pytorch-cuda=11.8 -c pytorch -c nvidia

-install openeye
$conda install -c openeye openeye-toolkits

(plus the openeye applications)
https://www.eyesopen.com/download-links?submissionGuid=5bc31ae0-e0c4-47b3-b2de-53569707b912
##start to down the OpenEye-applications-2023.1.0-redhat-RHEL8-x64.tar.gz
##copy link and put on cluster with 
$wget ‘LOOOONG link’
$tar -xzf download

-pip install swifter
-install RDKit
conda install -c conda-forge rdkit

https://github.com/aclyde11/RNNGenerator.git

PyRosetta 

https://www.pyrosetta.org/downloads
    • Use Eastcoast mirror
    • PyRosetta4.MinSizeRel.python38.linux.wheel/
    • Copy most recent link

wget --user=pose --password=foldtree https://graylab.jhu.edu/download/PyRosetta4/archive/release/PyRosetta4.Release.python38.linux.wheel/pyrosetta-2023.27+release.e3ce6ea-cp38-cp38-linux_x86_64.whl

pip install pyrosetta-2023.27+release.e3ce6ea-cp38-cp38-linux_x86_64.whl

-Get Grigorii’s ZINC data
cp -r /home/johnk/projects/RNN/ZINC/out.txt .
$ cp -r /home/johnk/projects/RNN/ZINC/vocab.txt .
$ cp -r /home/johnk/projects/RNN/ZINC/training_log.csv .
$ cp -r /home/johnk/projects/RNN/ZINC/autosave.model.pt .

Got to interactive mode
(put this in .bashrc)
alias development="srun --partition=gpu-debug --pty --account=was136 --ntasks-per-node=10 --nodes=1 --mem=96G --gpus=1 -t 00:30:00 --wait=0 --export=ALL /bin/bash"

alias devcpu="srun --partition=debug --pty --account=was138 --ntasks-per-node=10 --nodes=1 --mem=96G -t 00:30:00 --wait=0 --export=ALL /bin/bash"

$development #gets you to interactive mode for testing out GPU
$devcpu #gets you to interactive mode for testing CPU stuff

Used Grigorii’s version of RNNGenerator that was already on expanse                          

(Making new molecules based off ZINC database)

$ python RNNGenerator/infer.py -i ZINC/ --logdir ZINC/ -n 1000000 --batch_size 10000 -vr -o ZINC/samples.smi --maxlen 150 >> ZINC/infer.log 

### -i [input_folder with trained model and vocabulary]  -n [how many SMILES strings you want TO generate] -batch_size [How many SMILES strings to generate during each ROUND*depends on memory*] -vr [validate using RDKit] -o [output file name for final SMILES that validated via RDKit] –maxlen [length of SMILES strings 400+MW at this setting] >> [where any log information is stored as a file]

cp -r /home/johnk/projects/RNN/rnn_scripts .


### These are the scripts for selection of compounds for transfer learning

2d_fp.py ##calculates 2D similarity between generated compounds and template query

python rnn_scripts/2d_fp.py -database ZINC/samples.smi -queries taxol.smi 

## ZINC/samples.smi was generated in the previous step using RNNGenerator
##can also specify multiple queries 
## Taxol.smi had name at end of SMILES string 

 
### update rnn_scripts/openeye_runner.py 
Path to /home/millers7/projects/openeye/bin/omega2
Also, changed -flipper_maxcenters 3 ##used to be 6

rocs_cmds = get_fastrocs_cmds("/home/millers7/projects/taxol.mol2", [f.replace(".smi", ".oez") for f in files])

python rnn_scripts/openeye_runner.py -smiles ZINC/samples.smi -n_bathches 64 -prefix ZINC/omega/

**Full submit is in omega.slurm
Sbatch omega.slurm
#Check Queue
squeue -A was136

##submitting a job (here is a template)
cp /home/johnk/projects/RNN/t0001_10.slurm .  

##Only used 1k SMILES for test batch
python rnn_scripts/openeye_runner.py -smiles ZINC/samples.smi -n_bathches 64 -prefix ZINC/omega/

python rnn_scripts/fastrocs_parser.py -alignments ZINC/omega/*__*.csv -output ZINC/samples_3d.csv

#QED
python rnn_scripts/calc_qed.py -smiles ZINC/samples.smi

#calculate SCscore
python rnn_scripts/calc_scscore.py -smiles ZINC/samples.smi

#extract confs from oeb.gz files 
python confs_extractor.py -csv ZINC/samples_3d.csv -oeb-gz-dir ZINC/omega/ -outdir ZINC/confs
** could make this faster by trimming samples_3D.csv using the “True” filter from samples_final.csv

Need to write a command printer
python minimizer/minimizer.py -ligand-mol2 ZINC/confs/Mol_41_1_119.mol2 -protein-pdb 1jff.pdb -flexible-radii 10 -minimized-output ZINC/mini_1/Mol_41_1_119_1jff.pdb

###access the CPU cluster and calculate time for minimizations
sbatch minimization.slurm

Next is to trim (be liberal on first couple rounds, will easily converge otherwise)
THEN, rerun vocab.py on “hits” SMILES

**** NOW RESTART THE PROCESS****

-Check similarity (all by all tanimoto) *finger print analysis?
#Randomly pick 100 and compare (bootstrap 10x)

[NOTES:
python train.py -i mosesrun/ -b 1024 --logdir mosesrun/ -e 10
#create new folder for new model
*2nd round SMILES
*vocab
*autosave.model.pt
#Convert SMILES to numeric representation 
python model/vocab.py -i mosesrun/smiles.txt -o mosesrun --maxlen 318 --permute_smiles 5 --start -p 8 # use eight threads ]


##WORK FLOW###
mkdir round1
head -n 1000 first_samples.txt > round1/topscores.smi
cp mosesrun/model.autosave.pt round1/.
cp mosesrun/vocab.txt  round1/.

#convert to numeric rep.
python model/vocab.py -i mosesrun/smiles.txt -o mosesrun --maxlen 318 --permute_smiles 5 --start -p 8 # use eight threads

#training
python train.py -i mosesrun/ -b 1024 --logdir mosesrun/ -e 10


