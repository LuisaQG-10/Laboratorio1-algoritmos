"""
Laboratorio 1 - Análisis de Algoritmos
Documento: 1000883935

Implementaciones:
  - Fuerza Bruta   O(n²)
  - Divide y Vencerás  O(n log n)
"""
import time
import random
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns


# ───────────────────────────────────────────
# FUERZA BRUTA  O(n²)
# ───────────────────────────────────────────
def max_subarray_brute(arr):
    """Retorna (i, j, suma) del subarreglo de mayor suma."""
    n = len(arr)
    best, bi, bj = float('-inf'), 0, 0
    for i in range(n):
        s = 0
        for j in range(i, n):
            s += arr[j]
            if s > best:
                best, bi, bj = s, i, j
    return bi, bj, best

def _max_crossing(arr, low, mid, high):
    """Subarreglo máximo que cruza el punto medio."""
    ls, s, ml = float('-inf'), 0, mid
    for i in range(mid, low - 1, -1):
        s += arr[i]
        if s > ls:
            ls, ml = s, i

    rs, s, mr = float('-inf'), 0, mid + 1
    for j in range(mid + 1, high + 1):
        s += arr[j]
        if s > rs:
            rs, mr = s, j

    return ml, mr, ls + rs


def max_subarray_dc(arr, low=None, high=None):
    """Retorna (i, j, suma) usando divide y vencerás."""
    if low is None:
        low = 0
    if high is None:
        high = len(arr) - 1

    # Caso base
    if low == high:
        return low, high, arr[low]

    mid = (low + high) // 2
    ll, lh, ls = max_subarray_dc(arr, low, mid)
    rl, rh, rs = max_subarray_dc(arr, mid + 1, high)
    cl, ch, cs = _max_crossing(arr, low, mid, high)

    if ls >= rs and ls >= cs:
        return ll, lh, ls
    if rs >= ls and rs >= cs:
        return rl, rh, rs
    return cl, ch, cs


def run_experiment():
    sizes = [10, 50, 100, 200, 500, 1000]
    brute_times, dc_times = [], []

    random.seed(42)
    for n in sizes:
        arr = [random.randint(-100, 100) for _ in range(n)]
        reps = 200 if n <= 100 else 50 if n <= 500 else 20

        t0 = time.perf_counter()
        for _ in range(reps):
            max_subarray_brute(arr)
        brute_times.append((time.perf_counter() - t0) / reps * 1000)

        t0 = time.perf_counter()
        for _ in range(reps):
            max_subarray_dc(arr)
        dc_times.append((time.perf_counter() - t0) / reps * 1000)

    return sizes, brute_times, dc_times


def plot_results(sizes, bt, dt, save_path="grafica_subarreglo.png"):
    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(sizes, bt, 'o-', label='Fuerza Bruta  O(n²)',
            color='#E74C3C', lw=2.5, ms=7)
    ax.plot(sizes, dt, 's-', label='Divide y Vencerás  O(n log n)',
            color='#27AE60', lw=2.5, ms=7)
    ax.fill_between(sizes, bt, alpha=0.10, color='#E74C3C')
    ax.fill_between(sizes, dt, alpha=0.10, color='#27AE60')
    ax.set_xlabel('Tamaño de entrada (n)', fontsize=13)
    ax.set_ylabel('Tiempo promedio (ms)', fontsize=13)
    ax.set_title('Subarreglo Máximo — Fuerza Bruta vs Divide y Vencerás',
                 fontsize=13, fontweight='bold')
    ax.legend(fontsize=12)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"Gráfica guardada: {save_path}")


if __name__ == "__main__":
    # Arreglo del carné 20258335
    arr = [1, -5, 5, -5, 8, -8, 3, -9, 3, -5]

    i, j, s = max_subarray_dc(arr)
    print(f"[D&C]   Subarreglo máximo: {arr[i:j+1]}  suma={s}  índices=({i},{j})")

    i2, j2, s2 = max_subarray_brute(arr)
    print(f"[Bruta] Subarreglo máximo: {arr[i2:j2+1]}  suma={s2}  índices=({i2},{j2})")

    sizes, bt, dt = run_experiment()
    print("\n{'n':>6}  {'Bruta(ms)':>12}  {'D&C(ms)':>12}")
    for n, b, d in zip(sizes, bt, dt):
        print(f"{n:>6}  {b:>12.4f}  {d:>12.4f}")

    plot_results(sizes, bt, dt)