# Helper script (NOT part of the submission).
# Drops bar_ai and runs a1.py ... a8.py in order, like the graders do.
# Usage:
#   python3 run_all.py        -> reset + run all existing a*.py files
#   python3 run_all.py 4      -> reset + run a1.py ... a4.py only
import subprocess
import sys
from pathlib import Path

import mysql.connector

HERE = Path(__file__).resolve().parent
last = int(sys.argv[1]) if len(sys.argv) > 1 else 8

conn = mysql.connector.connect(host="localhost", user="root", password="root", port="3307")
cur = conn.cursor()
cur.execute("DROP DATABASE IF EXISTS bar_ai")
conn.close()
print("Dropped bar_ai (if it existed)\n")

for n in range(1, last + 1):
    f = HERE / f"a{n}.py"
    if not f.exists():
        print(f"a{n}.py not found - stopping")
        break
    print(f"===== a{n}.py =====", flush=True)
    r = subprocess.run([sys.executable, str(f)], cwd=HERE)
    if r.returncode != 0:
        print(f"\n!!! a{n}.py FAILED - fix it before continuing")
        sys.exit(1)
print("\nDone.")
