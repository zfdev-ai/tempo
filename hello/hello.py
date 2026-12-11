import os
import subprocess
from datetime import datetime

# Folder mounted as a persistent volume (see docker-compose.yaml).
# Anything written outside it is lost when the container is recreated.
DATA_DIR = "/data"
OUTPUT_FILE = os.path.join(DATA_DIR, "hello.txt")

print("Hello, World.")

# Check whether the GPU is visible inside the container
try:
    result = subprocess.run(["nvidia-smi"], capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print("nvidia-smi returned an error:")
        print(result.stderr)
except FileNotFoundError:
    print("nvidia-smi not found: the GPU is NOT visible inside the container")

# Persistence test: read what earlier runs left, then add one line
os.makedirs(DATA_DIR, exist_ok=True)

previous_lines = []
if os.path.exists(OUTPUT_FILE):
    with open(OUTPUT_FILE) as f:
        previous_lines = f.read().splitlines()

print(f"{OUTPUT_FILE} already had {len(previous_lines)} line(s) from earlier runs:")
for line in previous_lines:
    print(f"  {line}")

with open(OUTPUT_FILE, "a") as f:
    f.write(f"Hello, World. Current time: {datetime.now()}\n")

print(f"Added 1 line. {OUTPUT_FILE} now has {len(previous_lines) + 1} line(s).")

# Exit cleanly (code 0). With "restart: on-failure" Docker does not restart
# a container that finished without errors, so this runs once per deploy.
print("Done. Exiting.")
