import numpy as np
import matplotlib.pyplot as plt

t, msd = np.loadtxt('msd_Li.xvg', comments='#', unpack=True)

mask = t > 0
slope_loglog = np.gradient(np.log(msd[mask]), np.log(t[mask]))
plt.semilogx(t[mask], slope_loglog)
plt.axhline(1, color='k', ls='--')
plt.xlabel('t (ps)'); plt.ylabel('d log MSD / d log t'); plt.show()

lo, hi = 5000, 20000 # 5-20 ns
w = (t >= lo) & (t <= hi)
slope, intercept = np.polyfit(t[w], msd[w], 1)

D = slope / 6 * 1e-6
print(f"D = {D:.3e} m^2/s = {D*1e4:.3e} cm^2/s")

plt.plot(t, msd); plt.plot(t[w], slope*t[w] + intercept, 'r')
plt.xlabel('t (ps)'); plt.ylabel('MSD (nm$^2$)'); plt.show()
