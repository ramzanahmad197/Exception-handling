# Exception Handling in Python
# Runs all the parts of the assignment one by one.
# Usage: python main.py

import runpy

parts = [
    "01_error_types.py",
    "02_try_except.py",
    "03_common_exceptions.py",
    "04_overflow_underflow.py",
]

for number, name in enumerate(parts, start=1):
    print("\n" + "=" * 60)
    print(f"PART {number}: {name}")
    print("=" * 60 + "\n")
    runpy.run_path(name)
