import pandas as pd

def show_top(file, title):
    print(f"\n🔹 {title}")
    df = pd.read_csv(file).head(50)
    print(df[["word", "frequency"]])

show_top("layman_vocabulary.csv", "TOP LAYMAN WORDS")
show_top("student_vocabulary.csv", "TOP STUDENT WORDS")
show_top("professional_vocabulary.csv", "TOP PROFESSIONAL WORDS")
