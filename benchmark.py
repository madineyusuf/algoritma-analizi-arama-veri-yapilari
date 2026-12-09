import csv
import math
import os
import random
import time
import matplotlib.pyplot as plt
from data_structures import SortedArray, BST, AVLTree, HashTable


def generate_unique_keys(n, ordered=False):
    """32-bit işaretsiz benzersiz tamsayı anahtarlar üretir."""
    keys = random.sample(range(0, 2**32), n)
    if ordered:
        keys.sort()
    return keys


def build_queries(keys, num_queries=100_000):
    """Yarısı yapıda bulunan, yarısı bulunmayan 100.000 sorgu anahtarı üretir."""
    half = num_queries // 2
    n = len(keys)
    # Yapıda bulunan anahtarlar (n < 50.000 ise tekrarlı örnekleme yapılır)
    if n >= half:
        present = random.sample(keys, half)
    else:
        present = random.choices(keys, k=half)

    # Yapıda bulunmayan anahtarlar
    key_set = set(keys)
    absent = []
    while len(absent) < half:
        cand = random.randint(0, 2**32 - 1)
        if cand not in key_set:
            absent.append(cand)

    queries = present + absent
    random.shuffle(queries)
    return queries


def measure_single_run(struct_name, keys, queries):
    """Tek bir (veri yapısı, girdi) ikilisi için ekleme, arama süresi ve yüksekliği ölçer."""
    insert_time = 0.0
    height = "-"

    if struct_name == "SortedArray":
        ds = SortedArray()
        # Ödev kapsamı: Sıralı dizi anahtarlar bir kez sıralanarak kurulur ve yalnızca arama ölçülür
        ds.build(keys)
    elif struct_name == "BST":
        ds = BST()
        t0 = time.perf_counter()
        for k in keys:
            ds.insert(k)
        insert_time = time.perf_counter() - t0
        height = ds.get_height()
    elif struct_name == "AVL":
        ds = AVLTree()
        t0 = time.perf_counter()
        for k in keys:
            ds.insert(k)
        insert_time = time.perf_counter() - t0
        height = ds.get_height()
    elif struct_name == "HashTable":
        ds = HashTable()
        t0 = time.perf_counter()
        for k in keys:
            ds.insert(k)
        insert_time = time.perf_counter() - t0

    t0 = time.perf_counter()
    for q in queries:
        ds.search(q)
    search_time = time.perf_counter() - t0

    return insert_time, search_time, height


def run_benchmarks():
    sizes_random = [1_000, 5_000, 10_000, 50_000, 100_000, 500_000, 1_000_000]
    sizes_sorted = [1_000, 5_000, 10_000, 20_000, 50_000, 100_000, 500_000, 1_000_000]
    structures = ["SortedArray", "BST", "AVL", "HashTable"]
    repeats = 5
    num_queries = 100_000

    results = []

    for input_type, sizes in [("rastgele", sizes_random), ("artan", sizes_sorted)]:
        print(f"\n=== Girdi türü: {input_type.upper()} ===")
        ordered = (input_type == "artan")

        for n in sizes:
            # 20.000 noktası yalnızca artan sıralı BST üst sınırını gözlemlemek içindir
            if input_type == "artan" and n == 20_000:
                active_structs = ["BST"]
            elif input_type == "artan" and n > 20_000:
                active_structs = ["SortedArray", "AVL", "HashTable"]
            else:
                active_structs = structures

            print(f"Boyut n = {n:,} için veri ve sorgular hazırlanıyor...")
            # Tekrarlar arası adil karşılaştırma için 5 farklı veri kümesi hazırlanır
            datasets = []
            for _ in range(repeats):
                keys = generate_unique_keys(n, ordered=ordered)
                queries = build_queries(keys, num_queries=num_queries)
                datasets.append((keys, queries))

            for s_name in active_structs:
                ins_times = []
                srch_times = []
                heights = []

                for r in range(repeats):
                    keys, queries = datasets[r]
                    ins_t, srch_t, h = measure_single_run(s_name, keys, queries)
                    ins_times.append(ins_t)
                    srch_times.append(srch_t)
                    if h != "-":
                        heights.append(h)

                avg_ins = sum(ins_times) / repeats
                avg_srch = sum(srch_times) / repeats
                avg_h = round(sum(heights) / len(heights), 1) if heights else "-"

                # Teorik fonksiyon oranları (T_arama / f(n) ve T_ekleme / f(n))
                log_n = math.log2(n)
                ratio_n = avg_ins / n if avg_ins > 0 else 0.0
                ratio_nlogn = avg_ins / (n * log_n) if avg_ins > 0 else 0.0
                ratio_n2 = avg_ins / (n * n) if avg_ins > 0 else 0.0
                srch_ratio_logn = avg_srch / log_n

                results.append({
                    "girdi_turu": input_type,
                    "veri_yapisi": s_name,
                    "n": n,
                    "ort_ekleme_sn": round(avg_ins, 6),
                    "ort_arama_sn": round(avg_srch, 6),
                    "ort_yukseklik": avg_h,
                    "ekleme_bolu_n": f"{ratio_n:.3e}",
                    "ekleme_bolu_nlogn": f"{ratio_nlogn:.3e}",
                    "ekleme_bolu_n2": f"{ratio_n2:.3e}",
                    "arama_bolu_logn": f"{srch_ratio_logn:.3e}",
                })

                print(
                    f"  [{s_name:11s}] Ekleme: {avg_ins:.5f} sn | "
                    f"Arama (100k): {avg_srch:.5f} sn | Yükseklik: {avg_h}"
                )

    # Sonuçları CSV dosyasına kaydet
    csv_file = "benchmark_results.csv"
    with open(csv_file, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"\nTüm ölçümler '{csv_file}' dosyasına kaydedildi.")
    plot_results(results)


def plot_results(results):
    """Rapor için Süre - n grafiklerini oluşturur."""
    os.makedirs("plots", exist_ok=True)
    structures = ["SortedArray", "BST", "AVL", "HashTable"]
    markers = {"SortedArray": "o", "BST": "s", "AVL": "^", "HashTable": "D"}

    for input_type in ["rastgele", "artan"]:
        # 1. Ekleme Süresi Grafiği (SortedArray hariç)
        plt.figure(figsize=(9, 5))
        for s_name in ["BST", "AVL", "HashTable"]:
            subset = [r for r in results if r["girdi_turu"] == input_type and r["veri_yapisi"] == s_name]
            xs = [r["n"] for r in subset]
            ys = [r["ort_ekleme_sn"] for r in subset]
            plt.plot(xs, ys, marker=markers[s_name], label=s_name)

        plt.title(f"Ekleme Süresi - Veri Boyutu (Girdi: {input_type.capitalize()})")
        plt.xlabel("Eleman Sayısı (n)")
        plt.ylabel("Ortalama Ekleme Süresi (saniye)")
        plt.grid(True, linestyle="--", alpha=0.6)
        plt.legend()
        plt.tight_layout()
        plt.savefig(f"plots/ekleme_{input_type}.png", dpi=300)
        plt.close()

        # 2. Arama Süresi Grafiği (100.000 sorgu)
        plt.figure(figsize=(9, 5))
        for s_name in structures:
            subset = [r for r in results if r["girdi_turu"] == input_type and r["veri_yapisi"] == s_name]
            xs = [r["n"] for r in subset]
            ys = [r["ort_arama_sn"] for r in subset]
            plt.plot(xs, ys, marker=markers[s_name], label=s_name)

        plt.title(f"100.000 Sorgu Arama Süresi - Veri Boyutu (Girdi: {input_type.capitalize()})")
        plt.xlabel("Eleman Sayısı (n)")
        plt.ylabel("Ortalama Arama Süresi (saniye)")
        plt.grid(True, linestyle="--", alpha=0.6)
        plt.legend()
        plt.tight_layout()
        plt.savefig(f"plots/arama_{input_type}.png", dpi=300)
        plt.close()

    print("Grafikler 'plots/' klasörüne kaydedildi (ekleme_rastgele.png, arama_rastgele.png, ekleme_artan.png, arama_artan.png).")


if __name__ == "__main__":
    run_benchmarks()
