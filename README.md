# Generative_modeling
RNNGenerator is cloned from https://github.com/aclyde11/RNNGenerator

Check this:  Allocation.access-ci.org
Path: /expanse/lustre/projects/<ACCOUNT>/millers7/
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

git clone git@github.com:sven-miller/Generative_modeling.git 

PyRosetta 
#obtain license/agreement here:https://www.pyrosetta.org/downloads
    • Use Eastcoast mirror
    • PyRosetta4.MinSizeRel.python38.linux.wheel/
    • Copy most recent link

wget --user=pose --password=foldtree https://graylab.jhu.edu/download/PyRosetta4/archive/release/PyRosetta4.Release.python38.linux.wheel/pyrosetta-2023.27+release.e3ce6ea-cp38-cp38-linux_x86_64.whl

pip install pyrosetta-2023.27+release.e3ce6ea-cp38-cp38-linux_x86_64.whl

### Gupta parent model architecture

~/model/Gupta_model_architecture.py

### Parent model retrained on ZINC subset (used in manuscript)
Copy these files into new project directory
~/Generative_modeling/ZINC_training/autosave.model.pt
~/Generative_modeling/ZINC_training/vocab.txt
(reference logs)
log.txt
training_log.csv`

### Create reference directories
1) <PATH>/<TARGET> directory should contain *.sdf or *.mol2 template for ROCS screening
2) <PATH>/<SMILES_bank> directory should contain *.smi template for 2D comparison during parse (optional)

### Initial Inference
(Making new molecules based off ZINC database)
$cd ~/Generative_modeling/initial_inference/
$python initial_inference_split.py
$sbatch batch_inference.sb #update job names with <TARGET> names 
$cd ..

### -i [input_folder with trained model and vocabulary]  -n [how many SMILES strings you want to generate] -batch_size [How many SMILES strings to generate during each ROUND*depends on memory*] -vr [validate using RDKit] -o [output file name for final SMILES that validated via RDKit] –maxlen [length of SMILES strings 400+MW at this setting] >> [where any log information is stored as a file]

### Part2 Conformer Generation
$cd part2_omega
$python final_prep_omega_printer_round_2.py #update paths/accounts/etc.
$for i in *.sb; do echo 'sbatch '$i''; done > omega_submit.sh
$bash omega_submit.sh
$cd ..

### Part3 ROCS Screening
$cd part3_fROCS_job_printer
$python final_rocs_only_screen_printer_no_header.py #update paths/accounts/etc.
$sbatch batch_submit.sb #update job names with <TARGET> names
$cd ..

### Part4 Parse and Select
$cd part4_parse_analysis_prep_job_printer
$python final_parse_analyze_printer.py #update paths/accounts/etc.
- default is 3D, QED, SCscore selection, can change dominated_selection_3_criteria.py to dominated_selection.py in printer which includes 2D selection 
-update printer to include: 
command_template_x = "python rnn_scripts/2d_fp.py -database <PATH>/ROUND_x/samples.smi -queries <PATH>/SMILES_bank/<TARGET>.smi 
$for i in *.sb; do echo 'sbatch '$i''; done > parse_submit.sh
$bash parse_submit.sh
$cd ..

### Restart the process

### Part1 Retrain, Infer, Split
$cd ~/Generative_modeling/part1_train_infer_split_job_printer/ #update paths/accounts/etc.
$python initial_inference_split.py
$sbatch batch_inference.sb #update job names with <TARGET> names
$cd ..

 
### Extract confs from oeb.gz files from ROCS screen reference CSV file 
python confs_extractor.py -csv ZINC/samples_3d.csv -oeb-gz-dir ZINC/omega/ -outdir ZINC/confs
** could make this faster by trimming samples_3D.csv using the “True” filter from samples_final.csv or limiting the number of desired compounds

Rosetta Minization and I_sc filtering instrutions can be found here: https://github.com/sven-miller/Enamine_library_parameterization

