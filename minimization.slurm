#!/bin/bash
#SBATCH --job-name="min"
#SBATCH --output="minimizations_ZINC.%j.out"
#SBATCH --partition=compute
#SBATCH --nodes=16
#SBATCH --ntasks-per-node=128
#SBATCH --mem=249325M 
#SBATCH --account=was138
#SBATCH --export=ALL
#SBATCH -t 24:00:00


export LAUNCHER_SCHED=interleaved
export LAUNCHER_WORKDIR=$PWD
export LAUNCHER_JOB_FILE=local_minimize_cmds_2 #MAKE SURE TO UPDATE THIS FOR EACH FILE!!!!

${LAUNCHER_DIR}/paramrun



