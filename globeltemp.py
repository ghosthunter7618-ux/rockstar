import matplotlib.pyplot as plt
import numpy as np

# Approximate global temperature anomaly in °C (NASA, vs 1951-1980)
years = [2000, 2005, 2015, 2025, 2026]
temps = [0.26, 0.45, 0.39, 0.72, 1.01]

# Fit a straight trend line
slope, intercept = np.polyfit(years, temps, 1)
trend = [slope * y + intercept for y in years]

print(f"Warming rate: {slope * 10:.2f} °C per decade")

plt.plot(years, temps, "o-", label="Temperature anomaly")
plt.plot(years, trend, "r--", label="Trend")
plt.title("Global Temperature Change")
plt.xlabel("Year")
plt.ylabel("Anomaly (°C)")
plt.legend()
plt.show()