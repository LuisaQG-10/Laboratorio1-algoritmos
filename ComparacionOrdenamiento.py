"""
Implementaciones:
  - Merge Sort      O(n log n) - Divide y Vencerás
  - Insertion Sort  O(n²) - Iterativo

"""
import time
import random
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns


# 
# MERGE SORT  
# 
def merge_sort(arr):
    """Ordena arr usando divide y vencerás. Retorna lista nueva."""
    if len(arr) <= 1:
        return arr[:]
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)

def _merge(left, right):
    """Combina dos sublistas ordenadas en una sola ordenada."""
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]

# 
# INSERTION SORT  O(n²)
# 
def insertion_sort(arr):
    """Ordena arr usando inserción. Retorna lista nueva."""
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def run_experiment():
    sizes = [10, 50, 100, 500, 1000, 5000]
    ms_times, is_times = [], []

    random.seed(42)
    for n in sizes:
        arr = [random.randint(-1000, 1000) for _ in range(n)]
        reps = 100 if n <= 100 else 20 if n <= 1000 else 5

        t0 = time.perf_counter()
        for _ in range(reps):
            merge_sort(arr)
        ms_times.append((time.perf_counter() - t0) / reps * 1000)

        t0 = time.perf_counter()
        for _ in range(reps):
            insertion_sort(arr)
        is_times.append((time.perf_counter() - t0) / reps * 1000)

    return sizes, ms_times, is_times

def plot_results(sizes, ms, is_, save_path="grafica_ordenamiento.png"):
    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(sizes, ms, 'o-', label='Merge Sort  O(n log n)',
            color='#3498DB', lw=2.5, ms=7)
    ax.plot(sizes, is_, 's-', label='Insertion Sort  O(n²)',
            color='#E67E22', lw=2.5, ms=7)
    ax.fill_between(sizes, ms, alpha=0.10, color='#3498DB')
    ax.fill_between(sizes, is_, alpha=0.10, color='#E67E22')
    ax.set_xlabel('Tamaño de entrada (n)', fontsize=13)
    ax.set_ylabel('Tiempo promedio (ms)', fontsize=13)
    ax.set_title('Ordenamiento — Merge Sort vs Insertion Sort',
                 fontsize=13, fontweight='bold')
    ax.legend(fontsize=12)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"Gráfica guardada: {save_path}")

if __name__ == "__main__":
    # Arreglo del carné 20258335
    arr = [1, 5, 5, 5, 8, 8, 3, 9, 3, 5]

    ms_result = merge_sort(arr)
    is_result = insertion_sort(arr)
    print(f"Merge Sort     : {ms_result}")
    print(f"Insertion Sort : {is_result}")

    sizes, ms, is_ = run_experiment()
    print(f"\n{'n':>6}  {'MergeSort(ms)':>15}  {'InsertionSort(ms)':>18}")
    for n, m, i in zip(sizes, ms, is_):
        print(f"{n:>6}  {m:>15.4f}  {i:>18.4f}")

    plot_results(sizes, ms, is_)