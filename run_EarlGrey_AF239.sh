#!/bin/bash
#SBATCH --job-name=Earl_AF293
#SBATCH --cpus-per-task=24
#SBATCH --mem=64G
#SBATCH --time=48:00:00
#SBATCH --output=Earl_AF293_%j.log

CPU=24
module load earlgrey
earlGrey -g AF293.genome -s "Aspergillus_fumigatus_AF293" -o EarlGrey_AF293 -r fungi -t $CPU
