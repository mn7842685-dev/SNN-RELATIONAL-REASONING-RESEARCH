import numpy as np
import matplotlib.pyplot as plt

#neuron on parameter
v_rest = -70
v_threshold = -55
v_reset = -70

tau = 10
R = 10
I = 2
# simulation settings
dt = 0.001
duration = 100
time = np.arange(0, duration, dt)
# store voltage
voltage = np.zeros(len(time))
voltage[0] = v_rest
# store spike times
spike_times = []
# LIF  neuron simulation
for i in range(1 , len(time)):
    voltage[i] = voltage[i-1] +(dt/tau)*(
        -(voltage[i-1] - v_rest) + R*I
    
    )
    if voltage[i] >= v_threshold:
        spike_times.append(time[i])
        voltage[i] = v_reset
        print("reset at:" , time[i], "voltage:" , voltage[i])

#Display results
print("spike times:" , spike_times)
print("total spikes:" , len(spike_times))
print("first spike:" , spike_times[0])

#plot voltage
print("PROGRAM STARTED")
print("spike times:" , spike_times)
print("TOTAL spikes:" , len(spike_times))

plt.plot(time,voltage, label="membrane voltage")
plt.axhline(
    y=v_threshold,
    linestyle="--",
    label="threshold"

)
plt.xlabel("time(ms)")
plt.ylabel("times(mV)")
plt.title("LIF neuron - spiking respose")
plt.legend()
plt.grid()
plt.show()
