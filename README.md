# Finding TEs in Aspergillus fumigatus Genomes

This project identifies and annotates transposable elements (TEs) in two *Aspergillus fumigatus* strains (AF293 and CEA10) using two independent TE annotation pipelines: EDTA and EarlGrey.

## Scripts

### `run_EDTA_AF293.sh`
Runs the [EDTA](https://github.com/oushujun/EDTA) (Extensive de-novo TE Annotator) pipeline on the AF293 genome. Submits a SLURM job using 16 CPUs and 64 GB of memory with a 48-hour time limit. Uses `--anno 1` to generate genome annotations alongside the TE library.

### `run_EDTA_CEA10.sh`
Runs the EDTA pipeline on the CEA10 genome with identical resource settings as the AF293 job. Produces a TE library and genome annotation for the CEA10 strain.

### `run_EarlGrey_AF239.sh`
Runs the [EarlGrey](https://github.com/TobyBaril/EarlGrey) TE annotation pipeline on the AF293 genome. Submits a SLURM job using 24 CPUs and 64 GB of memory. Targets the `fungi` repeat database and labels the species as *Aspergillus fumigatus*.

### `count_TEs.py`
Counts transposable elements in one or more EDTA-format GFF3 annotation files. For each genome, it reports the number of `repeat_region` features broken down by `Classification` (e.g., `LTR/Gypsy`, `TIR/Tc1_Mariner`) with per-class subtotals and percentages. When multiple files are provided, it also prints a cross-genome comparison table.

**Usage:**
```bash
# After EDTA finishes:
python3 count_TEs.py AF293.fasta.mod.EDTA.TEanno.gff3 CEA10.fasta.mod.EDTA.TEanno.gff3

# On intermediate raw GFF3 files:
python3 count_TEs.py AF293.fasta.mod.EDTA.raw/AF293.fasta.mod.LTR.intact.raw.gff3 \
                     CEA10.fasta.mod.EDTA.raw/CEA10.fasta.mod.LTR.intact.raw.gff3
```
