import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

fs, signal = wavfile.read('aeiou.wav')
if signal.ndim > 1:
    signal = signal[:, 0]
N = len(signal)

group_size = int(0.01 * N)
step = group_size // 2

columns = []
for start in range(0, N - group_size + 1, step):
    group = signal[start : start + group_size]
    fft_mag = np.abs(np.fft.rfft(group))
    columns.append(fft_mag)

spectrogram = np.column_stack(columns)

spectrogram_db = 10 * np.log10(spectrogram**2 + 1e-12)

duration = N / fs
plt.figure(figsize=(10, 5))
plt.imshow(
    spectrogram_db,
    aspect='auto',
    origin='lower',
    extent=[0, duration, 0, fs / 2],
    cmap='inferno'
)
plt.colorbar(label='Power (dB)')
plt.xlabel('Time (s)')
plt.ylabel('Frequency (Hz)')
plt.savefig('grafic_ex6.pdf')
plt.show()