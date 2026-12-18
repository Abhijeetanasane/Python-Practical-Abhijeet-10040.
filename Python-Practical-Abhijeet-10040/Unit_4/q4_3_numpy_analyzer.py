# Name: Abhijeet | Roll No: 10040 | Unit: 4 | Question: 4.3
# NumPy Weather/Sales Matrix Analyzer
import numpy as np

rng = np.random.default_rng(42)
flat = rng.integers(50, 500, size=120).astype(float)   # 1D array of 120 values
data = flat.reshape(30, 4)                              # 30 days x 4 stores
weekly = data.reshape(3, 10, 4)                         # 3 blocks of 10 days x 4 stores
print("Shape:", flat.shape, "->", data.shape, "->", weekly.shape)

print("\nColumn-wise (per store):")
print(" sum   :", data.sum(axis=0))
print(" mean  :", data.mean(axis=0).round(2))
print(" std   :", data.std(axis=0).round(2))
print(" argmax (best day):", data.argmax(axis=0))
print("\nRow-wise (per day) first 5 totals:", data.sum(axis=1)[:5])

print("\nBlock 2, Store 3 slice:", weekly[1, :, 2])
print("First 7 days, stores 1-2:\n", data[:7, :2])

p90 = np.percentile(data, 90)
outliers = data[data > p90]
print(f"\n90th percentile = {p90:.2f}; outliers ({outliers.size}):", np.sort(outliers))

share = data / data.sum(axis=1, keepdims=True) * 100    # broadcasting
print("\nPercentage share (first 3 days):\n", share[:3].round(2))
with_tax = data * 1.18                                  # scalar broadcast (18% tax)
print("With 18% tax (first row):", with_tax[0].round(2))

# invalid values -> masked medians
dirty = data.copy()
dirty[[2, 11, 25], [0, 3, 1]] = -1                      # inject invalid entries
masked = np.ma.masked_less(dirty, 0)
medians = np.ma.median(masked, axis=0)
cleaned = np.where(masked.mask, medians, dirty)
print("\nColumn medians used:", medians.round(2))
print("Cleaned rows 2, 11, 25:\n", cleaned[[2, 11, 25]])
