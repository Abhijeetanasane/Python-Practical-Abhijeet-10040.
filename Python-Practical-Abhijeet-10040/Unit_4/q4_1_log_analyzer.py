# Name: Abhijeet | Roll No: 10040 | Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator
import random
import re
from collections import Counter
from datetime import datetime, timedelta

LEVELS = ["INFO", "WARNING", "ERROR"]
MESSAGES = ["User login successful", "Disk usage high", "Database connection failed",
            "Request processed", "Cache miss detected", "Timeout while calling service",
            "Backup completed", "Invalid token received"]

# --- generate sample log (write mode) ---
random.seed(1)
start = datetime(2025, 1, 1, 9, 0, 0)
with open("server.log", "w") as f:
    for i in range(25):
        ts = (start + timedelta(minutes=7 * i)).strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{ts} {random.choice(LEVELS)} {random.choice(MESSAGES)}\n")

# --- parse (read mode) ---
lines = words = chars = 0
severity = Counter()
word_counter = Counter()
with open("server.log", "r") as f:
    for line in f:
        lines += 1
        chars += len(line)
        words += len(line.split())
        parts = line.split(maxsplit=3)       # date, time, level, message
        severity[parts[2]] += 1
        word_counter.update(re.findall(r"[a-z]+", parts[3].lower()))

# --- report (write mode) ---
with open("report.txt", "w") as r:
    r.write("SERVER LOG REPORT\n" + "=" * 30 + "\n")
    r.write(f"Total lines     : {lines}\nTotal words     : {words}\nTotal characters: {chars}\n\n")
    r.write("Severity counts:\n")
    for lvl in LEVELS:
        r.write(f"  {lvl:<8}: {severity[lvl]}\n")
    r.write("\nTop 5 words (messages):\n")
    for w, c in word_counter.most_common(5):
        r.write(f"  {w:<12}{c}\n")

# --- audit (append mode) ---
with open("audit.txt", "a") as a:
    a.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print(open("report.txt").read())
print("report.txt written; audit.txt appended.")
