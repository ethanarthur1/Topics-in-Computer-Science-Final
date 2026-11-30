import os
import shutil
from pathlib import Path
import subprocess
import sys

scales = [i/10 for i in range(9, 4, -1)]

for i in scales:
	print(i)

	dir_path = Path("scale" + str(i).replace(".", ""))

	dir_path.mkdir(exist_ok=True)

	shutil.copy2("in.lmp", dir_path / "in.lmp")
	shutil.copy2("job.sh", dir_path / "job.sh")


	with open(str(dir_path / "job.sh"), "r", encoding="utf-8") as f:
		lines = f.readlines()

	lines[1] = "#SBATCH --job-name=lifsi_scale_" + str(i).replace(".", "") + "\n"

	with open(str(dir_path / "job.sh"), "w", encoding="utf-8", newline="\n") as f:
		f.writelines(lines)


	subprocess.run(["py", "scale_charges.py", "data.lmp", str(dir_path / "data.lmp"), str(i)])



