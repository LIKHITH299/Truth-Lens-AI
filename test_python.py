import sys
import os

with open('python_test_output.txt', 'w') as f:
    f.write(f"Python version: {sys.version}\n")
    f.write(f"CWD: {os.getcwd()}\n")
    try:
        import pandas
        f.write(f"Pandas version: {pandas.__version__}\n")
    except Exception as e:
        f.write(f"Pandas import failed: {e}\n")
