import Bio
import sys
from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction
from Bio import SeqIO
from Bio.SeqRecord import SeqRecord
from Bio.SeqFeature import SeqFeature, SimpleLocation
#q1
thrL = Seq("ATGAAACGCATTAGCACCACCATTACCACCACCATCACCATTACCACAGGTAACGGTGCGGGCTGA")
print(len(thrL))
print(f"GC content: {gc_fraction(thrL)}")
print(thrL.complement())
print(thrL.reverse_complement())
print(thrL.transcribe())
print(thrL.translate())
print(thrL.translate(to_stop=True))
print(thrL.count('ACC'))
print(f"last codon: {thrL[-1]}")
print(f"first 12 bases of rc: {thrL.reverse_complement()[:12]}")
#q2
records = list(SeqIO.parse("lab_genes.fasta", "fasta"))
print("length of records", len(records))

for record in records:
    gc = gc_fraction(record.seq) * 100
    protein = record.seq.translate(to_stop=True)
print(f"{record.id},{len(record.seq)},{gc:.1f},{protein}")

high_gc = [r for r in records if gc >= 50]
count = SeqIO.write(high_gc, "lab_high_gc.fasta", "fasta")
print("records written to lab_high_gc.fasta", count)
#q3
mystery = Seq("CCATGGCTTGGAAATAGCATGCCCTAA")
rc = mystery.reverse_complement()
frames = []
for s in (mystery, rc):
    for i in range(3):
        sub = s[i:]
        sub = sub[:len(sub) - len(sub) % 3]
        protein = str(sub.translate())
        frames.append(protein)
        print(protein)
#q4
plasmid_seq = Seq("GGATCCTTATGGCTAGCAAAGGAGAAGAACTTTTCACTTAAGAATTCCC")
record = SeqRecord(plasmid_seq, id="PLAB001", name="PLAB001")
record.annotations["molecule_type"] = "DNA"
bamhi = SeqFeature(SimpleLocation(0, 6), type="misc_feature", qualifiers={"note": "bamhi site"})
cds = SeqFeature(SimpleLocation(8, 41, strand=1), type="CDS", qualifiers={"gene": "lab A", "translation": "MASKGEELFT"})
ecor1 = SeqFeature(SimpleLocation(41, 47), type="misc_feature", qualifiers={"note": "ecor1 site"})

record.features.append(bamhi)
record.features.append(cds)
record.features.append(ecor1)

SeqIO.write(record, "lab_construct.gb", "genbank")

new_record = SeqIO.read("lab_construct.gb", "genbank")

for f in new_record.features:
    start = int(f.location.start)
    end = int(f.location.end)

    if "gene" in f.qualifiers:
        label = f.qualifiers["gene"][0]
    else:
        label = f.qualifiers["note"][0]

    print(f.type, start, end, label)

for f in new_record.features:
    if f.type == "CDS":
        dna = f.extract(new_record.seq)
        protein = str(dna.translate(to_stop=True))
        stored = f.qualifiers["translation"][0]
        print(protein)
        print(stored)
        print(protein == stored)


