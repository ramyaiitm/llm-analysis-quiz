#!/usr/bin/env python
import subprocess
import sys
import time
import os

# Change to the script's directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Start uvicorn in a subprocess
proc = subprocess.Popen(
    [sys.executable, "-m", "uvicorn", "main:app", "--host", "127.0.0.1", "--port", "8000"],
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True
)

try:
    # Keep the subprocess alive and print output
    for line in proc.stdout:
        print(line, end="")
        sys.stdout.flush()
except KeyboardInterrupt:
    print("\nShutting down...")
    proc.terminate()
    proc.wait()
