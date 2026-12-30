import numpy as np
import matplotlib.pyplot as plt

# 1. Neuron parameters
v_rest = -70.0
v_threshold = -55.0
v_reset = -70.0

tau = 10.0
R = 10.0
I = 3.0

# 2. Simulation settings
dt = 0.01
duration = 100.0
refractory_period = 2.0

time = np.arange(0, duration, dt)

# 3. Initialize variables
voltage = np.zeros(len(time))
voltage[0] = v_rest

spike_times = []
refractory_until = 0.0

# 4. LIF neuron simulation
for i in range(1, len(time)):

    if time[i] < refractory_until:
        voltage[i] = v_reset

    else:
        voltage[i] = voltage[i-1] + (dt / tau) * (
            -(voltage[i-1] - v_rest) + R * I
        )

        if voltage[i] >= v_threshold:
            spike_times.append(time[i])
            voltage[i] = v_reset
            refractory_until = time[i] + refractory_period

# 5. Display results
print("Maximum voltage:", np.max(voltage))
print("Spike times (ms):", spike_times)
print("Total spikes:", len(spike_times))
if len(spike_times)>=2:
 intervals = np.diff(spike_times)
 average_isi = np.mean(intervals)
 firing_frequency = 1000 / average_isi
 print("average ISI:" , average_isi, "ms")
 print("firing frequency:" , firing_frequency , "hz") 
else:
   print("not enough spikes to calculate frequency.")


# 6. Plot membrane voltage
plt.figure(figsize=(10, 5))

plt.plot(time, voltage, label="Membrane voltage")
plt.axhline(
    y=v_threshold,
    linestyle="--",
    label="Threshold (-55 mV)"
)

# Mark spike events
plt.scatter(
    spike_times,
    [v_threshold] * len(spike_times),
    marker="^",
    label="Spike events"
)

plt.xlabel("Time (ms)")
plt.ylabel("Voltage (mV)")
plt.title("LIF Neuron with Refractory Period")
plt.legend()
plt.grid()

plt.show()