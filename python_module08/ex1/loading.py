#!/usr/bin/env python3

import importlib.util


def check_validation(import_file: str, request_result: list[str]) -> bool:
    if not importlib.util.find_spec(import_file):
        print(f"[KO] {import_file} - {request_result[1]}")
        return False
    print(f"[OK] {import_file} - {request_result[0]}")
    return True


def main() -> None:
    print("\nLOADING STATUS: Loading programs...")
    print("\nChecking dependencies:")

    result: list[bool] = []
    all_file: list[str] = ["pandas", "numpy", "requests", "matplotlib"]
    pitch: list[list[str]] = [
        [" Data manipulation ready", " Data manipulation not ready"],
        ["Numerical computation ready", "Numerical computation not ready"],
        [" Network access ready", " Network access not ready"],
        [" Visualization ready", " Visualization not ready"],
    ]

    for i, j in zip(all_file, pitch):
        check: bool = check_validation(i, j)
        result.append(check)

    print("\nAnalyzing Matrix data...")
    if all(result):
        print("Processing 1000 data points...")

        try:
            import numpy as np
            import matplotlib.pyplot as plt

            x = np.linspace(0, 10, 50)
            y = np.linspace(0, 1, 50)

            plt.plot(x, y)
            plt.title("matrix_analysis")
            plt.xlabel("axe_x")
            plt.ylabel("axe_y")
            plt.savefig("matrix_analysis.png")

            print(
                "\nAnalysis complete!" "\nResults saved to: matrix_analysis.png"
            )
        except Exception as e:
            print(f"[ERROR]: {e}")

    else:
        print(
            "\n\t---\nPlease, install all package request to run the programm correctly.\n\t---"
        )


if __name__ == "__main__":
    main()
