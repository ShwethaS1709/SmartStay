
import sys
import pandas as pd
import numpy as np


def check_environment():
    print("SmartStay Data Engineering Project")
    print("----------------------------------")

    print(f"Python Version: {sys.version}")
    print(f"Pandas Version: {pd.__version__}")
    print(f"NumPy Version: {np.__version__}")

    print("Environment verification successful!")


if __name__ == "__main__":
    check_environment()
