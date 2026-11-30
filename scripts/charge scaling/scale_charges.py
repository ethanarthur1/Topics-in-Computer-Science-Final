import sys, re

ION_TYPES = {1, 2, 3, 4, 5}

inp, out, factor = sys.argv[1], sys.argv[2], float(sys.argv[3])
mode = sys.argv[4] if len(sys.argv) > 4 else "ions"

lines = open(inp).read().replace("\r\n", "\n").split("\n")
res, in_atoms, qsum_old, qsum_new, n = [], False, 0.0, 0.0, 0
for ln in lines:
    s = ln.strip()
    if s.startswith("Atoms"):
        in_atoms = True; res.append(ln); continue
    if in_atoms and re.match(r"^[A-Z]", s):
        in_atoms = False
    if in_atoms and s and not s.startswith("#"):
        body, _, comment = ln.partition("#")
        f = body.split()
        t, q = int(f[2]), float(f[3])
        qsum_old += q
        if mode == "all" or t in ION_TYPES:
            q *= factor
        qsum_new += q; n += 1
        f[3] = f"{q:.6f}"
        ln = " ".join(f) + (f"  #{comment}" if comment else "")
    res.append(ln)

open(out, "w").write("\n".join(res))
print(f"{n} atoms; net charge before {qsum_old:.6f}, after {qsum_new:.6f}; mode={mode}")
