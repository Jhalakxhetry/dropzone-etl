import subprocess
import sys

for script in ["src/load_staging.py", "src/build_star.py"]:
    print(f"---{script}---")
    subprocess.run([sys.executable, script], check=True)
    