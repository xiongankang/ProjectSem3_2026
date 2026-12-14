# generate_sim_data.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# 参数设置
start_humidity = 65.0
dry_rate = 0.12
period_amp = 2.2
noise_std = 1.4
interval_min = 30
total_hours = 48

# 生成时间序列
time_list = []
current_time = datetime.now()
for _ in range(int(total_hours * 60 / interval_min)):
    time_list.append(current_time)
    current_time += timedelta(minutes=interval_min)

t = np.arange(len(time_list))
trend = start_humidity - dry_rate * t
oscillation = period_amp * np.sin(2 * np.pi * t / 16)
noise = np.random.normal(loc=0, scale=noise_std, size=len(t))
humidity_raw = trend + oscillation + noise
humidity_raw = np.clip(humidity_raw, 30, 70)

df = pd.DataFrame({
    "timestamp": time_list,
    "humidity": humidity_raw
})
df.to_csv("sim_raw.csv", index=False, encoding="utf-8")
print("✅ Raw simulated data saved to sim_raw.csv")
print(f"Total samples: {len(df)}")

# 绘制原始图
plt.figure(figsize=(10, 5))
plt.plot(df["timestamp"], df["humidity"], label="Simulated Raw Humidity")
plt.xlabel("Time")
plt.ylabel("Soil Humidity (%)")
plt.title("Raw Simulated Time Series")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("sim_raw_plot.png", dpi=300)
plt.close()
print("✅ sim_raw_plot.png saved")
