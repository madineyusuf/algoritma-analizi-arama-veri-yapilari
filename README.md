# Algoritma Analizi Projesi — Konu 1: Arama Veri Yapıları

**Bursa Teknik Üniversitesi**  
Mühendislik ve Doğa Bilimleri Fakültesi — Bilgisayar Mühendisliği Bölümü  
**Ders:** Algoritma Analizi ve Tasarımı
**Hazırlayan:** Madina Yusupova  -24360859922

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
