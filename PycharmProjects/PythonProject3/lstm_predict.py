# lstm_predict.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

df = pd.read_csv("preprocessed.csv")
data = df["humidity_norm"].values

seq_len = 5
def create_seq(data_arr, seq_length):
    x_list, y_list = [], []
    for i in range(len(data_arr) - seq_length):
        x_list.append(data_arr[i:i+seq_length])
        y_list.append(data_arr[i+seq_length])
    return np.array(x_list), np.array(y_list)

X_seq, y_seq = create_seq(data, seq_len)
X_seq = X_seq.reshape((X_seq.shape[0], X_seq.shape[1], 1))

# 划分训练测试集
split_rate = 0.8
split_idx = int(len(X_seq) * split_rate)
X_train = X_seq[:split_idx]
X_test = X_seq[split_idx:]
y_train = y_seq[:split_idx]
y_test = y_seq[split_idx:]

# 搭建 LSTM
model = Sequential()
model.add(LSTM(32, input_shape=(seq_len, 1)))
model.add(Dense(1))
model.compile(optimizer="adam", loss="mse")

history = model.fit(
    X_train, y_train,
    epochs=30,
    batch_size=4,
    validation_data=(X_test, y_test),
    verbose=1
)

y_pred_norm = model.predict(X_test)

# 反归一化还原数值
min_raw = df["humidity_denoised"].min()
max_raw = df["humidity_denoised"].max()
y_test_rescale = y_test * (max_raw - min_raw) + min_raw
y_pred_rescale = y_pred_norm * (max_raw - min_raw) + min_raw

mse_lstm = mean_squared_error(y_test_rescale, y_pred_rescale)
print(f"LSTM Test MSE: {mse_lstm:.4f}")

plt.figure(figsize=(10, 5))
plt.plot(y_test_rescale, label="True Value")
plt.plot(y_pred_rescale, label="LSTM Prediction", color="green")
plt.xlabel("Test Sample Index")
plt.ylabel("Soil Humidity (%)")
plt.title("LSTM Prediction Result")
plt.legend()
plt.tight_layout()
plt.savefig("lstm_result.png", dpi=300)
plt.close()
print("✅ lstm_result.png saved")
