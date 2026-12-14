# preprocess.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("sim_raw.csv")

# 移动平均降噪
window = 3
df["humidity_denoised"] = df["humidity"].rolling(window=window, center=True).mean()
df = df.dropna()

# 描述性统计
mean_val = np.mean(df["humidity_denoised"])
std_val = np.std(df["humidity_denoised"])
max_val = np.max(df["humidity_denoised"])
min_val = np.min(df["humidity_denoised"])

print(f"Mean: {mean_val:.4f}")
print(f"Std:  {std_val:.4f}")
print(f"Max:  {max_val:.4f}")
print(f"Min:  {min_val:.4f}")

# Min‑Max 归一化
min_data = df["humidity_denoised"].min()
max_data = df["humidity_denoised"].max()
df["humidity_norm"] = (df["humidity_denoised"] - min_data) / (max_data - min_data)

df.to_csv("preprocessed.csv", index=False, encoding="utf-8")
print("✅ Saved preprocessed.csv")

# 降噪对比图
plt.figure(figsize=(10, 5))
plt.plot(df.index, df["humidity"], label="Raw", alpha=0.4)
plt.plot(df.index, df["humidity_denoised"], label="Denoised", color="red")
plt.xlabel("Sample Index")
plt.ylabel("Soil Humidity (%)")
plt.title("Raw vs Denoised Data")
plt.legend()
plt.tight_layout()
plt.savefig("denoise_plot.png", dpi=300)
plt.close()
print("✅ denoise_plot.png saved")
