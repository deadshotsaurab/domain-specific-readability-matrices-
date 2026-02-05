import re
import pandas as pd

# ----------------------------
# Load vocabularies
# ----------------------------
layman_vocab = set(pd.read_csv("layman_vocabulary.csv")["word"])
student_vocab = set(pd.read_csv("student_vocabulary.csv")["word"])
professional_vocab = set(pd.read_csv("professional_vocabulary.csv")["word"])

# ----------------------------
# Tokenizer
# ----------------------------
def tokenize(text):
    return re.findall(r'\b[a-z]{2,}\b', text.lower())

# ----------------------------
# Readability function
# ----------------------------
def analyze_article(text):
    words = tokenize(text)

    if not words:
        return "No text detected"

    layman_count = sum(1 for w in words if w in layman_vocab)
    student_count = sum(1 for w in words if w in student_vocab)
    professional_count = sum(1 for w in words if w in professional_vocab)

    total = len(words)

    scores = {
        "Layman": layman_count / total * 100,
        "Student": student_count / total * 100,
        "Professional": professional_count / total * 100
    }

    level = max(scores, key=scores.get)

    return level, scores

# ----------------------------
# Test with input article
# ----------------------------
if __name__ == "__main__":
    print("\nPaste article text (press ENTER twice to finish):\n")

    lines = []
    while True:
        line = input()
        if line.strip() == "":
            break
        lines.append(line)

    article = " ".join(lines)

    level, scores = analyze_article(article)

    print("\n📊 READABILITY ANALYSIS")
    for k, v in scores.items():
        print(f"{k}: {v:.2f}%")

    print(f"\n✅ FINAL LEVEL: {level}")
