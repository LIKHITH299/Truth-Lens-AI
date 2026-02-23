import sys
import os

modules = ['pandas', 'numpy', 'sklearn', 'sklearn.model_selection', 'sklearn.feature_extraction.text', 'sklearn.linear_model', 'sklearn.metrics', 'fastapi', 'uvicorn']

with open('import_test.log', 'w') as f:
    f.write(f"Python path: {sys.path}\n\n")
    for mod in modules:
        try:
            __import__(mod)
            f.write(f"SUCCESS: {mod}\n")
        except ImportError as e:
            f.write(f"FAILED: {mod} ({e})\n")
        except Exception as e:
            f.write(f"ERROR: {mod} ({e})\n")
