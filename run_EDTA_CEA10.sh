#!/bin/bash -l
#SBATCH --job-name=EDTA_CEA10
#SBATCH --cpus-per-task=16
#SBATCH --mem=64G
#SBATCH --time=48:00:00
#SBATCH --output=EDTA_CEA10_%j.log

module load edta/2.2.0
cd ~/A-fumigatus_project/

EDTA.pl --genome CEA10.fasta --species others --anno 1 --threads 16
