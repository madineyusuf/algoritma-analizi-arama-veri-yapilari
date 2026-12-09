import os
import random
import time
import urllib.request
from data_structures import SortedArray, BST, AVLTree, HashTable

DATASET_URL = "https://raw.githubusercontent.com/dwyl/english-words/master/words_alpha.txt"
DATASET_FILE = "words_dataset.txt"


def load_or_download_dataset(min_records=100_000):
    """En az 100.000 kayıt içeren açık bir sözcük listesi indirir veya yerelden okur."""
    if not os.path.exists(DATASET_FILE):
        print(f"Açık sözcük listesi indiriliyor ({DATASET_URL})...")
        try:
            urllib.request.urlretrieve(DATASET_URL, DATASET_FILE)
            print(f"Veri kümesi '{DATASET_FILE}' olarak kaydedildi.")
        except Exception as e:
            print(f"İndirme başarısız ({e}), yerel yedek sözlük oluşturuluyor...")
            with open(DATASET_FILE, "w", encoding="utf-8") as f:
                for i in range(120_000):
                    f.write(f"term_record_{i:06d}\n")

    with open(DATASET_FILE, "r", encoding="utf-8") as f:
        words = list({line.strip().lower() for line in f if line.strip()})

    assert len(words) >= min_records, f"Kayıt sayısı yetersiz: {len(words)}"
    return words


def run_application(num_queries=5_000):
    words = load_or_download_dataset(min_records=100_000)
    # Gerçekçi ve dengeli ağaç/tablo oluşumu için sözcükleri karıştırıyoruz
    random.seed(42)
    random.shuffle(words)
    n = len(words)
    print(f"\nUygulama Veri Kümesi: {n:,} benzersiz sözcük yüklendi.")

    # Yarısı sözlükte bulunan, yarısı bulunmayan sorgular hazırlanır
    half = num_queries // 2
    present_queries = random.sample(words, half)
    absent_queries = [f"nonexistent_word_{i}_xyz" for i in range(half)]
    queries = present_queries + absent_queries
    random.shuffle(queries)

    structures = {
        "SortedArray": SortedArray(),
        "BST": BST(),
        "AVL": AVLTree(),
        "HashTable": HashTable(),
    }

    print(f"\nVeri yapıları oluşturuluyor ve {num_queries:,} sorgu çalıştırılıyor...\n")
    print(f"{'Veri Yapısı':<14} | {'Kurulum/Ekleme (sn)':<20} | {'Arama Süresi (sn)':<18} | {'Bulunan':<10}")
    print("-" * 72)

    for name, ds in structures.items():
        t0 = time.perf_counter()
        if name == "SortedArray":
            ds.build(words)
        else:
            for w in words:
                ds.insert(w)
        build_time = time.perf_counter() - t0

        t0 = time.perf_counter()
        found_count = 0
        for q in queries:
            if ds.search(q):
                found_count += 1
        search_time = time.perf_counter() - t0

        assert found_count == half, f"{name} için beklenen sonuç sayısı uyuşmadı!"
        print(f"{name:<14} | {build_time:<20.5f} | {search_time:<18.5f} | {found_count}/{num_queries}")

    # Örnek etkileşimli kelime kontrolü çıktısı (raporda göstermek için)
    sample_tests = ["algorithm", "computer", "bursa", "bilgisayar_muhendisligi_2026"]
    print("\nÖrnek Sözcük Sorguları (HashTable & AVL Doğrulaması):")
    for w in sample_tests:
        in_avl = structures["AVL"].search(w)
        in_hash = structures["HashTable"].search(w)
        status = "Sözlükte VAR" if in_avl else "Sözlükte YOK"
        print(f"  - '{w}': {status} (AVL={in_avl}, Hash={in_hash})")


if __name__ == "__main__":
    run_application(num_queries=5_000)
