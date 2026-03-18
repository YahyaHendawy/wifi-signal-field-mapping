import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("../03_raw_data/wifi_measurements.csv", delimiter=",", encoding="utf-8-sig")

plt.figure(figsize=(8, 6))

img = plt.imshow(
    data,
    cmap="coolwarm",
    interpolation="bicubic",
    origin="upper"
)

for i in range(data.shape[0]):
    for j in range(data.shape[1]):
        plt.text(j, i, f"{int(data[i, j])}", ha="center", va="center", color="white")

plt.title("Wi-Fi Signal Strength Map")
plt.xlabel("Room X Position")
plt.ylabel("Room Y Position")
plt.colorbar(img, label="RSSI (dBm)")

plt.savefig("../05_results/wifi_heatmap_smooth.png", dpi=300, bbox_inches="tight")
plt.show()
