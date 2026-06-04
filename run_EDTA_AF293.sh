#!/bin/bash -l
#SBATCH --job-name=EDTA_AF293
#SBATCH --cpus-per-task=16
#SBATCH --mem=64G
#SBATCH --time=48:00:00
#SBATCH --output=EDTA_AF293_%j.log

module load edta/2.2.0
cd ~/A-fumigatus_project/

EDTA.pl --genome AF293.fasta --species others --anno 1 --threads 16
