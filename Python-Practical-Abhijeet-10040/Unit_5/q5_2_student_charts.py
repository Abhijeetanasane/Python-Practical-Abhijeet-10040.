# Name: Abhijeet | Roll No: 10040 | Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
df = pd.DataFrame(rng.integers(35, 100, size=(25, 5)), columns=subjects)
df.insert(0, "Student", [f"S{i:02d}" for i in range(1, 26)])
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

def grade(p):
    return "A" if p >= 85 else "B" if p >= 75 else "C" if p >= 60 else "D" if p >= 50 else "F"

df["Grade"] = df["Percentage"].apply(grade)
avg = df[subjects].mean()
print(df.head(), "\n\nSubject averages:\n", avg.round(2))

# (a) Bar chart
colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"]
plt.figure(figsize=(8, 5))
bars = plt.bar(avg.index, avg.values, color=colors, label="Average marks")
for b in bars:
    plt.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.5,
             f"{b.get_height():.1f}", ha="center")
plt.title("Average Marks per Subject"); plt.xlabel("Subject"); plt.ylabel("Marks")
plt.grid(axis="y", linestyle="--", alpha=0.5); plt.legend()
plt.savefig("bar_chart.png", dpi=300, bbox_inches="tight"); plt.close()

# (b) Pie chart with exploded top slice
counts = df["Grade"].value_counts()
explode = [0.1 if g == counts.idxmax() else 0 for g in counts.index]
plt.figure(figsize=(6, 6))
plt.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode, shadow=True)
plt.legend(title="Grade", loc="best"); plt.title("Grade Distribution")
plt.savefig("pie_chart.png", dpi=300, bbox_inches="tight"); plt.close()

# (c) Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=8, color="#4C72B0", edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages"); plt.xlabel("Percentage"); plt.ylabel("Number of students")
plt.grid(True, linestyle="--", alpha=0.5); plt.legend()
plt.savefig("histogram.png", dpi=300, bbox_inches="tight"); plt.close()
print("Saved bar_chart.png, pie_chart.png, histogram.png")
