import matplotlib.pyplot as plt
import json
from urllib.request import urlopen

url = "http://127.0.0.1:8000/scores.json"

with urlopen(url, timeout=20) as response:
    data = json.load(response)

students = data["students"]

if not students:
    raise SystemExit("No student data found.")

names = []
scores = []

for student in students:
    names.append(student["name"])
    scores.append(student["score"])

average = sum(scores) / len(scores)

print("Student Names:", names)
print("Student Scores:", scores)
print("Total Marks:", sum(scores))
plt.figure(figsize=(10, 6))

bars = plt.bar(names, scores, color="#2874A6", width=0.6)

plt.axhline(
    y=average,
    color="red",
    linestyle="--",
    linewidth=2,
    label=f"Average Score = {average:.2f}"
)

plt.bar_label(bars, label_type="center",
              color="white", fontweight="bold")

plt.title("Student Test Score Analysis", fontsize=16)
plt.xlabel("Student Names", fontsize=12)
plt.ylabel("Marks Obtained", fontsize=12)

plt.ylim(0, 100)
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.3)

plt.tight_layout()
plt.savefig("student_scores.png", dpi=300)
plt.show()
print("Average Score:", average)