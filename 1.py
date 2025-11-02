import matplotlib.pyplot as plt
import numpy as np
plt.ion()
fig, ax = plt.subplots(1, 1)
x = np.arange(0, 50, 1)
y = np.random.normal(25, 2, 50) # Temperature random values
line, = ax.plot(x, y, 'r-')
ax.set_xlabel('Time (s)')
ax.set_ylabel('Temperature (°C)')
ax.set_title('Live Temperature Telemetry')
for _ in range(50):
 y  = np.append(y[1:], np.random.normal(25,2))
line.set_ydata(y)
plt.pause(0.1)
plt.ioff()
plt.show()
