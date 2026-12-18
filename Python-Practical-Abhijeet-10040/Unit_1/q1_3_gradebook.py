# Name: Abhijeet | Roll No: 10040 | Unit: 1 | Question: 1.3
# Immutable Student Gradebook Analytics
def letter(p):
    return "A" if p >= 90 else "B" if p >= 75 else "C" if p >= 60 else "D" if p >= 40 else "F"

n = int(input("Number of students: "))
data = []
for _ in range(n):
    roll = int(input("Roll no: "))
    name = input("Name: ")
    marks = tuple(float(input(f"  Marks in subject {j + 1} (0-100): ")) for j in range(4))
    data.append((roll, name, marks))
students = tuple(data)                       # nested immutable tuple

records = []
for roll, name, (m1, m2, m3, m4) in students:   # tuple unpacking
    total = m1 + m2 + m3 + m4
    pct = total / 4
    records.append((roll, name, total, pct, letter(pct)))
records = tuple(records)

print(f"\n{'Roll':<6}{'Name':<15}{'Total':>8}{'Pct':>8}{'Grade':>7}")
for roll, name, total, pct, g in records:
    print(f"{roll:<6}{name:<15}{total:>8.1f}{pct:>8.2f}{g:>7}")

topper = max(records, key=lambda r: r[3])
lowest = min(records, key=lambda r: r[3])
print(f"\nTopper : {topper[1]} ({topper[3]:.2f}%)")
print(f"Lowest : {lowest[1]} ({lowest[3]:.2f}%)")

print("\nSubject-wise averages:")
for i, col in enumerate(zip(*[s[2] for s in students]), 1):
    print(f"  Subject {i}: {sum(col) / len(col):.2f}")

passed_all = sum(1 for s in students if all(m >= 40 for m in s[2]))
print("Students passing all subjects:", passed_all)

ranked = tuple(r[1] for r in sorted(records, key=lambda r: r[3], reverse=True))
print("Ranking:", ranked)
