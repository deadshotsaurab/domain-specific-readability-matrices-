import pandas as pd
import matplotlib.pyplot as plt

# Load CSVs
layman = pd.read_csv("layman_vocabulary.csv")
student = pd.read_csv("student_vocabulary.csv")
professional = pd.read_csv("professional_vocabulary.csv")

# Sort by frequency
layman = layman.sort_values("frequency", ascending=False)
student = student.sort_values("frequency", ascending=False)
professional = professional.sort_values("frequency", ascending=False)

# Plot
plt.figure()

plt.plot(layman["frequency"].values, label="Layman")
plt.plot(student["frequency"].values, label="Student")
plt.plot(professional["frequency"].values, label="Professional")

plt.xlabel("Word Rank")
plt.ylabel("Frequency")
plt.title("Vocabulary Frequency Comparison Across Levels")
plt.legend()
plt.show()
