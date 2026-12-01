import pandas as pd

blast_file = "results/GXXC14NM016-Alignment-HitTable.csv"

columns = [
    "Query_ID",
    "Subject_ID",
    "Percent_Identity",
    "Alignment_Length",
    "Mismatches",
    "Gap_Opens",
    "Query_Start",
    "Query_End",
    "Subject_Start",
    "Subject_End",
    "E_value",
    "Bit_Score"
]

df = pd.read_csv(blast_file, names=columns)

annotations = {
    "PV521823.1": ["Homo sapiens", "Isolate 27", 16570],
    "PV521819.1": ["Homo sapiens", "Isolate 23", 16578],
    "PV521813.1": ["Homo sapiens", "Isolate 17", 16570],
    "PV521809.1": ["Homo sapiens", "Isolate 13", 16568],
    "PX403004.1": ["Homo sapiens", "Isolate MEN002", 16567]
}

df["Organism"] = df["Subject_ID"].map(
    lambda x: annotations.get(x, ["Unknown", "Unknown", None])[0]
)

df["Description"] = df["Subject_ID"].map(
    lambda x: annotations.get(x, ["Unknown", "Unknown", None])[1]
)

df["Genome_Length"] = df["Subject_ID"].map(
    lambda x: annotations.get(x, ["Unknown", "Unknown", None])[2]
)

df.to_csv("results/annotation_table.csv", index=False)

print("Annotation table created successfully!")
print(df.head())
