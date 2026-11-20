import time
import numpy as np
import matplotlib.pyplot as plt


def dft(x):
    N = len(x)
    n = np.arange(N)
    k = n.reshape((N, 1))
    F = np.exp(-2j * np.pi * k * n / N)
    return F @ x


def fft(x):
    N = len(x)
    if N <= 1:
        return x

    even = fft(x[0::2])
    odd = fft(x[1::2])

    result = np.zeros(N, dtype=complex)

    for k in range(N // 2):
        shift = np.exp(-2j * np.pi * k / N) * odd[k]
        result[k] = even[k] + shift
        result[k + N // 2] = even[k] - shift

    return result


Ns = [128, 256, 512, 1024, 2048, 4096, 8192]
t_dft, t_fft, t_np = [], [], []

#np.fft.fft(np.random.random(128))

for N in Ns:
    x = np.random.random(N)

    start = time.perf_counter()
    dft(x)
    t_dft.append(time.perf_counter() - start)

    start = time.perf_counter()
    fft(x)
    t_fft.append(time.perf_counter() - start)

    start = time.perf_counter()
    np.fft.fft(x)
    t_np.append(time.perf_counter() - start)

plt.figure(figsize=(8, 5))
plt.plot(Ns, t_dft, label='DFT')
plt.plot(Ns, t_fft, label='FFT')
plt.plot(Ns, t_np, label='numpy.fft')
plt.yscale('log')
plt.legend()
plt.savefig('grafic_ex1.pdf')
plt.show()
