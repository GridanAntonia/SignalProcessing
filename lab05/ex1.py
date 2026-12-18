import numpy as np
import matplotlib.pyplot as plt
import csv

data = np.genfromtxt('Train.csv', delimiter=',')
x = data[1:, 2]
N = len(x)

# a, b, c
Ts = 3600 # secunde intr-o ora
Fs = 1 / Ts
nr_zile = N / 24
Fmax = Fs / 2 # Fmax <= Fs / 2

# d
X = np.fft.fft(x)
X_mod = abs(X / N)
X_half = X_mod[:N // 2]
f = Fs * np.linspace(0, N // 2, N // 2) / N

plt.figure(figsize=(10, 4))
plt.plot(f, X_half)
plt.xlabel('Frecvente (Hz)')
plt.ylabel('|X(f)/N|')
plt.grid(True)
plt.savefig('grafic_ex1.pdf')
plt.show()

# e
media = np.mean(x)
print(f"Media semnalului: {media:.2f}")
print(f"Modulul la 0 Hz (inainte): {X_half[0]:.2f}")

x_centered = x - media
X_c = np.fft.fft(x_centered)
X_c_half = abs(X_c / N)[:N // 2]

print(f"Media dupa eliminare: {np.mean(x_centered):.2e}")
print(f"Modulul la 0 Hz (dupa): {X_c_half[0]:.2e}")

plt.figure(figsize=(10, 4))
plt.plot(f, X_c_half)
plt.xlabel('Frecvente (Hz)')
plt.ylabel('|X(f)/N|')
plt.savefig('grafic_ex1_e.pdf')
plt.grid(True)
plt.show()

# f

cresc = np.argsort(X_c_half)
descresc = np.flip(cresc)
top4 = descresc[:4]

for i in range(4):
    idx = top4[i]
    print(f"Locul {i + 1}: frecventa = {f[idx]:.4e} Hz, modul = {X_c_half[idx]:.2f}")

# T = 1 / f
# 1 : 2 ani aprox
# 2 : 381 zile -> 1 an
# 3 : 1 zi
# 4: 254 zile -> 8 luni aprox

# g

date_ore = []
with open('Train.csv', 'r') as fisier:
    cititor = csv.reader(fisier)
    next(cititor)
    for rand in cititor:
        date_ore.append(rand[1])

start_idx = 12816
luna = x[start_idx : start_idx + 30 * 24]

plt.figure(figsize=(10, 4))
plt.plot(np.arange(start_idx, start_idx + len(luna)), luna)
plt.xlabel('Esantioane')
plt.ylabel('Nr masini')
plt.grid(True)
plt.savefig('grafic_ex1_g.pdf')
plt.show()

# h

# determinam ora si ziua din ciclul zilnic/saptamanal. Asociem scaderile bruste cu zilele de weekend.
# asociem scaderile neasteptate din an cu sarbatorile cu data fixa
# Posibile neajunsuri: zgomot, date neconcludente ( accident care rezulta intr-un trafic scazut, se confunda cu o zi de weekend)

# i

fc = 0.1 * Fmax
freqs_full = np.fft.fftfreq(N, d=3600.0)

X_filt = X.copy()
X_filt[np.abs(freqs_full) > fc] = 0
x_filt = np.fft.ifft(X_filt).real

plt.figure(figsize=(10, 4))
plt.plot(np.arange(start_idx, start_idx + len(luna)), luna, alpha=0.6, label='Semnal brut')
plt.plot(np.arange(start_idx, start_idx + len(luna)),
         x_filt[start_idx : start_idx + len(luna)],
         label='Semnal filtrat (fc = 0.1 * f_max)')
plt.xlabel('Esantioane')
plt.ylabel('Nr masini')
plt.legend()
plt.grid(True)
plt.savefig('grafic_ex1_i.pdf')
plt.show()

