# Task 02: Database Search and Annotation

## Project Overview
This project demonstrates DNA sequence similarity searching using NCBI BLASTn and annotation of matching sequences using the NCBI Nucleotide Database.

## Objective
- Perform DNA sequence similarity searching.
- Identify homologous sequences using BLASTn.
- Retrieve sequence annotations from NCBI.
- Analyse sequence identity and alignment statistics.
- Prepare a biological annotation table.

## Query Sequence
- Organism: Homo sapiens
- Gene: MT-CO1 (Cytochrome c oxidase subunit I)
- Reference Accession: NC_012920.1
- Coordinates: 5904–7445
- Sequence Length: 1542 bp
- Format: FASTA

## Tools and Databases
- NCBI BLASTn
- NCBI Nucleotide Database
- NCBI Entrez E-utilities
- Python
- Pandas
- Linux (Ubuntu/WSL)
- Git and GitHub

## Methodology

1. Prepared the human mitochondrial COX1 query sequence in FASTA format.
2. Submitted the sequence to NCBI BLASTn.
3. Downloaded the BLAST alignment hit table.
4. Examined sequence identity, alignment length, mismatches and E-values.
5. Retrieved the top five matching accession records using NCBI Entrez.
6. Extracted organism and sequence description information.
7. Created an annotation table using Python and Pandas.

## Results

- BLAST hit table: 101 non-empty records.
- Query length: 1542 bp.
- Top sequence identity: 100%.
- Alignment length: 1542 bp.
- Mismatches: 0.
- Gap openings: 0.
- E-value: 0.0.
- Bit score: 2848.

The top five annotated database records belong to Homo sapiens.

## Project Structure

```text
Task02_Database_Search_Annotation/
│
├── data/
│   └── query_sequence.fasta
│
├── results/
│   ├── GXXC14NM016-Alignment-HitTable.csv
│   ├── annotation_table.csv
│   └── top5_annotations.gb
│
├── scripts/
│   └── create_annotation.py
│
├── search_parameters.txt
└── README.md
```

## How to Run

Install Pandas:

```bash
pip install pandas
```

Execute the annotation script:

```bash
python scripts/create_annotation.py
```

## Conclusion

The human mitochondrial COX1 query sequence was successfully searched against the NCBI nucleotide database using BLASTn.

The top matching sequences showed 100% identity across the complete 1542 bp query region.

The top five matching records were retrieved and annotated using NCBI Entrez.

## Author
Nandini Chittipaka

Bioinformatics Trainee
