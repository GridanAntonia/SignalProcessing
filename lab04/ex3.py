import numpy as np
import matplotlib.pyplot as plt

f0, f1, f2 = 13, 7, 1
fs = 30  # fs > 2 * f0
N = 1000

t = np.linspace(0, 1, N)
esantioane = np.arange(fs) / fs

x0 = np.cos(2 * np.pi * f0 * t)
x1 = np.cos(2 * np.pi * f1 * t)
x2 = np.cos(2 * np.pi * f2 * t)

s0 = np.cos(2 * np.pi * f0 * esantioane)
s1 = np.cos(2 * np.pi * f1 * esantioane)
s2 = np.cos(2 * np.pi * f2 * esantioane)

fig, axs = plt.subplots(4, 1, figsize=(8, 8), sharex=True)

axs[0].plot(t, x0, color='blue')
axs[0].set_title('Original signal')

axs[1].plot(t, x0, color='purple')
axs[1].plot(esantioane, s0, 'o', color='gold')
axs[1].set_title(f'Original signal sampled at fs = {fs} Hz')

axs[2].plot(t, x1, color='pink')
axs[2].plot(esantioane, s1, 'o', color='gold')
axs[2].set_title(f'f = {f1} Hz')

axs[3].plot(t, x2, color='orange')
axs[3].plot(esantioane, s2, 'o', color='gold')
axs[3].set_title(f'f = {f2} Hz')
axs[3].set_xlabel('Time (s)')

plt.tight_layout()
plt.savefig('grafic_ex3.pdf')
plt.show()