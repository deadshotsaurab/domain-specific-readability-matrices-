import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("professional_vocabulary.csv")

plt.figure()
plt.scatter(range(len(df)), df["frequency"])
plt.xlabel("Word Rank (sorted)")
plt.ylabel("Frequency")
plt.title("Professional Vocabulary – Frequency Distribution")
plt.show()
