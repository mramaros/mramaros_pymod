#!/usr/bin/env python3
import os
import sys

if not os.environ.get('VIRTUAL_ENV'):
    print("MATRIX STATUS: You're still plugged in\n")
    print(f"Current Python: {sys.prefix}")
    print(f"Virtual Environment: {os.environ.get('VIRTUAL_ENV')} detected")

    print("WARNING: You're in the global environment!"
            "The machines can see everything you install.")

    print("\nTo enter the construct, run:")
    print("python -m venv matrix_env"
            "\nsource matrix_env/bin/activate # On Unix"
            "\nmatrix_env\\Scripts\\activate # On Windows")
    print("\nThen run this program again.")

else:
    print("MATRIX STATUS: Welcome to the construct")
    name_get= os.environ.get('VIRTUAL_ENV')
    env_name = os.path.basename(name_get)
    print(f"Current Python: {env_name}")
    print(f"Virtual Environment: ")
    print("\nSUCCESS: You're in an isolated environment!"
          "\nSafe to install packages without affecting"
          "\nthe global system.")
    print("Package installation path:"
          f"\n{os.environ.get('VIRTUAL_ENV')}")
