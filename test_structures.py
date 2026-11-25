import random
from data_structures import SortedArray, BST, AVLTree, HashTable


def run_automated_tests(num_trials=50, dataset_size=500):
    print(f"{num_trials} adet otomatik test başlatılıyor (her küme boyutu: {dataset_size})...")

    for trial in range(1, num_trials + 1):
        # 32-bit işaretsiz tamsayı anahtarlar üretilir
        keys = [random.randint(0, 2**32 - 1) for _ in range(dataset_size)]
        reference_set = set(keys)

        # 4 veri yapısı oluşturulur ve anahtarlar eklenir
        sorted_arr = SortedArray()
        sorted_arr.build(keys)

        bst = BST()
        avl = AVLTree()
        hash_table = HashTable()

        for k in keys:
            bst.insert(k)
            avl.insert(k)
            hash_table.insert(k)

        # 1. AVL ağacının denge koşulu (invariant) denetlenir
        assert avl.is_balanced(), f"Test #{trial} sırasında AVL denge hatası oluştu"

        # 2. Sorgu kümesi oluşturulur: yarısı yapıda bulunan, yarısı rastgele anahtarlar
        present_queries = random.sample(list(reference_set), k=min(100, len(reference_set)))
        random_queries = [random.randint(0, 2**32 - 1) for _ in range(100)]
        all_queries = present_queries + random_queries

        # 3. Tüm veri yapılarının arama sonuçları dilin hazır set yapısıyla karşılaştırılır
        for q in all_queries:
            expected = q in reference_set
            assert sorted_arr.search(q) == expected, f"Test #{trial}: {q} anahtarında SortedArray hatası"
            assert bst.search(q) == expected, f"Test #{trial}: {q} anahtarında BST hatası"
            assert avl.search(q) == expected, f"Test #{trial}: {q} anahtarında AVL hatası"
            assert hash_table.search(q) == expected, f"Test #{trial}: {q} anahtarında HashTable hatası"

    print("BAŞARILI: 50 otomatik testin tamamı hatasız geçildi! AVL dengesi ve arama sonuçları doğrulandı.")


if __name__ == "__main__":
    run_automated_tests()
