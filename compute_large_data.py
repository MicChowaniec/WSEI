import math
import multiprocessing as mp
import numpy as np
import time
import matplotlib.pyplot as plt


def compute_numpy(x):
    return np.cos(x) + np.log(x + 1) ** 2


def compute_fragment_python(x_chunk):
    return [math.cos(x) + math.log(x + 1) ** 2 for x in x_chunk]


def main():
    x_start = 1.0
    x_end = 200_000      # zwiększ jeśli sprzęt pozwala
    step = 0.01

    x = np.arange(x_start, x_end, step)
    n = len(x)

    cpu_count = mp.cpu_count()
    process_counts = [1, 2, 4, cpu_count]

    print(f"Liczba punktów: {n:,}\n")

    times = {}

    # =========================
    # NUMPY (1 proces)
    # =========================
    print("=== NumPy (1 proces) ===")
    t0 = time.perf_counter()
    compute_numpy(x)
    t1 = time.perf_counter()
    times["NumPy"] = t1 - t0
    print(f"Czas: {times['NumPy']:.3f} s\n")

    # =========================
    # PYTHON + MULTIPROCESSING
    # =========================
    print("=== Python + multiprocessing ===")

    times["Python"] = {}

    for p in process_counts:
        chunks = np.array_split(x, p)

        t0 = time.perf_counter()
        if p == 1:
            compute_fragment_python(x)
        else:
            with mp.Pool(p) as pool:
                pool.map(compute_fragment_python, chunks)
        t1 = time.perf_counter()

        times["Python"][p] = t1 - t0
        print(f"{p} proces(y): {times['Python'][p]:.3f} s")

    # =========================
    # TABELA
    # =========================
    print("\n=== TABELA WYNIKÓW ===")
    print("Metoda                  | Procesy | Czas [s]")
    print("--------------------------------------------")
    print(f"NumPy                   |    1    | {times['NumPy']:.3f}")
    for p in process_counts:
        print(f"Python + multiprocessing | {p:^7} | {times['Python'][p]:.3f}")

    # =========================
    # WYKRES
    # =========================
    labels = ["NumPy"]
    values = [times["NumPy"]]

    for p in process_counts:
        labels.append(f"Python ({p})")
        values.append(times["Python"][p])

    plt.figure(figsize=(10, 6))
    plt.bar(labels, values)
    plt.ylabel("Czas wykonania [s]")
    plt.title("Porównanie metod obliczeń funkcji")
    plt.xticks(rotation=30)
    plt.grid(axis="y")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
