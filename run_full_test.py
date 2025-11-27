#!/usr/bin/env python
"""
Test runner that starts the server in a subprocess and runs the demo test.
"""
import subprocess
import time
import sys
import os
import signal

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Start server
print("Starting uvicorn server on 127.0.0.1:8000...")
server_proc = subprocess.Popen(
    [sys.executable, "-m", "uvicorn", "main:app", "--host", "127.0.0.1", "--port", "8000"],
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
    bufsize=1
)

# Wait for server to start
time.sleep(4)

try:
    # Run test
    print("\n" + "="*80)
    print("Running demo test...")
    print("="*80 + "\n")
    
    test_proc = subprocess.run(
        [sys.executable, "tests/test_demo.py", "22f3002140@ds.study.iitm.ac.in", "secret"],
        timeout=180
    )
    
finally:
    # Cleanup
    print("\n" + "="*80)
    print("Shutting down server...")
    print("="*80)
    server_proc.terminate()
    try:
        server_proc.wait(timeout=5)
    except subprocess.TimeoutExpired:
        server_proc.kill()
        server_proc.wait()
    
    # Print solver.log if it exists
    try:
        with open("solver.log", "r") as f:
            print("\nSolver log contents:")
            print("-" * 80)
            print(f.read())
    except FileNotFoundError:
        print("\nNo solver.log file created (test may have failed before audio step)")
