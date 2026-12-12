# Algoritma Analizi Projesi — Konu 1: Arama Veri Yapıları

**Bursa Teknik Üniversitesi**  
Mühendislik ve Doğa Bilimleri Fakültesi — Bilgisayar Mühendisliği Bölümü  
**Ders:** Algoritma Analizi ve Tasarımı
**Hazırlayan:** Madina Yusupova - 24360859922

---

## Proje Hakkında

Bu proje, temel arama veri yapılarının zaman ve bellek karmaşıklıklarını kuramsal olarak analiz etmek ve farklı girdi dağılımları (*rastgele* ve *artan sıralı*) altında deneysel performanslarını karşılaştırmak amacıyla geliştirilmiştir. Tüm veri yapıları, Python dilinin yerleşik arama yapıları (`dict`, `set`) kullanılmadan sıfırdan gerçeklenmiştir.

### Gerçeklenen Veri Yapıları
1. **Sıralı Dizide İkili Arama (`SortedArray`):** $O(n \log n)$ kurulum sonrası $O(\log n)$ ikili arama.
2. **İkili Arama Ağacı (`BST`):** Derin ağaçlarda özyineleme sınırına (`RecursionError`) takılmamak için yinelemeli (*iterative*) ekleme ve arama.
3. **AVL Ağacı (`AVLTree`):** Denge faktörünü $\{-1, 0, +1\}$ aralığında tutan ve **LL, RR, LR, RL** dönme operasyonlarıyla $O(\log n)$ yüksekliği garanti eden dengeli ikili arama ağacı.
4. **Ayrı Zincirleme Özet Tablosu (`HashTable`):** Doluluk oranı ($\alpha = n/m$) $0.75$ eşiğini aştığında kapasiteyi iki katına çıkaran (*rehashing*) özet tablosu.

---

## Depo Yapısı

```text
algoritma-analizi-arama-veri-yapilari/
├── data_structures.py      # 4 arama veri yapısının sıfırdan gerçeklenmesi
├── test_structures.py      # 50 farklı veri kümesi üzerinde otomatik doğrulama testleri
├── benchmark.py            # Deneysel süre/yükseklik ölçümleri ve grafik üretimi
├── real_world_app.py       # 370.105 sözcüklük gerçek veri kümesi üzerinde uygulama
├── benchmark_results.csv   # Deneysel ölçüm sonuçları ve teorik oran tablosu
├── plots/                  # Süre - n performans grafikleri (PNG, 300 DPI)
└── README.md


## Kurulum ve Çalıştırma

### 1. Gereksinimler
Grafik çizimi için `matplotlib` kütüphanesi gereklidir:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install matplotlib
```

### 2. Doğrulama Testlerini Çalıştırma
50 farklı rastgele anahtar kümesi üzerinde tüm yapıların doğruluğunu ve AVL denge koşulunu test eder:
```bash
python3 test_structures.py
```

### 3. Deneysel Ölçümleri ve Grafikleri Üretme
$n = 1.000$ ile $n = 1.000.000$ arasındaki boyutlarda (artan sıralı BST için $n \le 20.000$) 5 tekrarlı ölçümleri çalıştırır, `benchmark_results.csv` ve `plots/` içerisindeki grafikleri oluşturur:
```bash
python3 benchmark.py
```

### 4. Gerçek Hayat Uygulaması (370.105 Sözcük)
Açık kaynaklı sözlük veri kümesini indirir, 4 veri yapısına yükler ve 5.000 arama sorgusunun süresini karşılaştırır:
```bash
python3 real_world_app.py
```

---

## Özet Deneysel Bulgular

* **Artan Sıralı Girdi Kırılması:** Klasik `BST`, $n = 20.000$ artan sıralı elemanda yüksekliği $20.000$ olan bağlı listeye dönüşmüş (100.000 sorgu: `19.11 sn`), `AVL` ağacı ise $n = 1.000.000$ elemanda dahi yüksekliğini `20.0` seviyesinde tutarak aramayı `0.11 sn` sürede tamamlamıştır.
* **Gerçek Hayat Sözlük Testi (370.105 kelime, 5.000 sorgu):** `HashTable` (`0.00174 sn`), `AVL` (`0.00343 sn`), `BST` (`0.00415 sn`) ve `SortedArray` (`0.00539 sn`) ile en yüksek arama hızına ulaşmıştır.