import matplotlib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#q1
temps = np.arange(20, 71, 5)
activity = np.array([12, 20, 35, 52, 70, 85, 92, 78, 45, 18, 5])

plt.plot(temps, activity, marker='o')
plt.show()

opt_temp = temps[np.argmax(activity)]    #returns index of highest activity
opt_activity = activity.max()

figure,axes = plt.subplots()
axes.plot(temps, activity, marker='o', linestyle='dashed', color ="blue")
axes.axvline(opt_temp, linestyle='dashed', color ="red")
axes.annotate()

#q2
genes = ["GAPDH", "ACTB", "TP53", "MYC", "EGFR"]
control = np.array([950, 1200, 310, 150, 420])
treated = np.array([940, 1180, 610, 75, 430])

x = np.arange(len(genes))
width = 0.2
plt.bar(x-width, control, width, label="Control", color ="pink")
plt.bar(x+width, treated, width, label="Treated", color ="blue")

plt.xticks(x, labels=genes)
plt.legend()
plt.show()

fold_change = np.round(control/treated, 2)
for i in range(len(genes)):
  print(genes[i], ":", fold_change[i])

#q3
rng = np.random.default_rng(7)
length = rng.integers(50, 800, size=100) # amino acids
weight = length * 0.11 + rng.normal(0, 3, size=100) # kDa (about 110 Da per residue)
membrane = rng.random(100) < 0.3

plt.scatter(length[membrane], weight[membrane], marker='o', alpha=0.5, color = "pink", label = "Membranous" )
plt.scatter(length[~membrane], weight[~membrane], marker='*', alpha=0.5, color = "black", label = "soluble" )
plt.xlabel("length")
plt.ylabel("weight")
plt.title("Weight of membrane")
plt.legend()

plt.savefig("protein_size.png", dpi=150)
plt.show()

#q4
rng = np.random.default_rng(3)
organisms = ["E. coli", "S. cerevisiae", "P. falciparum", "S. coelicolor"]
mean_gc = [51, 38, 19, 72]

figure , axes = plt.subplots(2,2)

#q5
df = pd.read_csv('diabetes.csv')
print(df.columns.tolist())

print(df.head(10))

print(df["Blood Pressure"].mean())

print(df.iloc[:4,2:5])
