import MDAnalysis as mda
import numpy as np
import matplotlib.pyplot as plt
import sys

TIMESTEP_FS = 2.0
SKIP_STEPS = 0

data_filename = sys.argv[1]
trajectory_filename = sys.argv[2]

u = mda.Universe(data_filename, trajectory_filename,
                 topology_format='DATA', format='LAMMPSDUMP')

#   Li = type 1, FSI = types 2-5, DMC = 6-10, TTE = 11-23
mobile = u.select_atoms('type 1')

steps, pos = [], []
for ts in u.trajectory:
    step = ts.data['step']
    if step < SKIP_STEPS:
        continue
    steps.append(step)
    pos.append(mobile.positions.copy())
    
pos = np.array(pos)
steps = np.array(steps)

n_frames = len(steps)
dt_ps = (steps[1] - steps[0]) * TIMESTEP_FS / 1000.0
lag_ps = np.arange(n_frames) * dt_ps

msd = np.zeros(n_frames)
for lag in range(1, n_frames):
    disp = pos[lag:] - pos[:-lag]
    msd[lag] = np.mean(np.sum(disp**2, axis=-1))

msd_nm2 = msd / 100.0
half = n_frames // 2

np.savetxt('msd_Li.xvg', np.c_[lag_ps[:half], msd_nm2[:half]],
           header='LagTime(ps) MSD(nm^2)', comments='# ')

plt.loglog(lag_ps[1:half], msd_nm2[1:half])
plt.xlabel('Lag time (ps)'); plt.ylabel('MSD (nm$^2$)')
plt.show()