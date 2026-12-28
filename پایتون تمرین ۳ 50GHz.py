# Exercise 3 - Chapter 14: DWDM C+L band capacity
c = 299_792_458  # speed of light, m/s
lambda_min = 1530e-9
lambda_max = 1625e-9
spacing_ghz = 50
capacity_per_channel_gbps = 100

f_high = c / lambda_min
f_low = c / lambda_max
bandwidth_ghz = (f_high - f_low) / 1e9

channels = int(bandwidth_ghz // spacing_ghz)
total_gbps = channels * capacity_per_channel_gbps

print(f"Bandwidth: {bandwidth_ghz:.2f} GHz")
print(f"Channels: {channels}")
print(f"Total capacity: {total_gbps/1000:.2f} Tbps")
