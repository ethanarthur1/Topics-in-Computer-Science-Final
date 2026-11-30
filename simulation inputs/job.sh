#!/bin/bash
#SBATCH --job-name=lifsi
#SBATCH --partition=icelake
#SBATCH --nodes=1
#SBATCH --ntasks=4
#SBATCH --cpus-per-task=2
#SBATCH --time=48:00:00
#SBATCH --mem=8G
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=example@email.com

module purge
module use /gpfs/users/a1204390/easybuild_rhel9/modules/all
module load LAMMPS/29Aug2024_update2-foss-2023a-kokkos
module load OpenSSL/1.1nosystem

cd "$SLURM_SUBMIT_DIR"

export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK
echo "NTASKS=$SLURM_NTASKS OMP_NUM_THREADS=$OMP_NUM_THREADS"

mpirun -np $SLURM_NTASKS lmp -sf omp -pk omp $SLURM_CPUS_PER_TASK -in in.lmp
