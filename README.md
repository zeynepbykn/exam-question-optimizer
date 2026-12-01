# Exam Question Optimizer

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)

## 📌 Proje Hakkında

Exam Question Optimizer, Algoritmalar dersi kapsamında
geliştirilen bir sınav sorusu seçme ve optimizasyon
uygulamasıdır.

Projenin amacı, belirli bir sınav süresi içerisinde toplam
eğitsel değeri mümkün olduğunca yüksek olan bir soru
paketi oluşturmaktır.

Greedy (Açgözlü) ve Dynamic Programming (Dinamik Programlama)
yaklaşımları aynı problem üzerinde uygulanarak çalışma
süresi, bellek kullanımı ve çözüm kalitesi açısından
karşılaştırılacaktır.

Uygulama, Python programlama dili ve Streamlit kullanıcı
arayüzü kullanılarak geliştirilecektir.

## 🎯 Projenin Amaçları

- Gerçek bir optimizasyon problemini algoritmik olarak çözmek.
- Merge Sort, Greedy ve 0/1 Knapsack algoritmalarını uygulamak.
- Farklı algoritmik yaklaşımları karşılaştırmak.
- Zaman ve bellek karmaşıklıklarını incelemek.
- Deneysel performans analizi gerçekleştirmek.
- Kullanıcı dostu ve etkileşimli bir arayüz geliştirmek.

## 📋 Problem Tanımı

Her soru aşağıdaki özelliklere sahiptir:

| Özellik | Açıklama |
|---|---|
| ID | Benzersiz soru kimliği |
| Title | Soru başlığı |
| Duration | Tahmini çözüm süresi (dakika) |
| Value | Eğitsel değer |
| Topic | Sorunun ait olduğu konu |

Kullanıcı tarafından belirlenen sınav süresi aşılmadan,
toplam eğitsel değeri maksimum yapan bir soru paketinin
oluşturulması hedeflenmektedir.

### Problem Kısıtları

- Her soru en fazla bir kez seçilebilir.
- Toplam çözüm süresi sınav süresini aşamaz.
- Soru süreleri ve eğitsel değerleri pozitif tam sayıdır.
- Her sorunun benzersiz bir ID değeri bulunmalıdır.
- Konu bilgisi gösterilir ancak ilk sürümde konu kotası uygulanmaz.

## 🧠 Kullanılan Algoritmalar

### 1. Merge Sort

Sorular, eğitsel değer / çözüm süresi oranına göre
büyükten küçüğe sıralanacaktır.

Sıralama algoritması hazır sıralama fonksiyonları
kullanılmadan geliştirilecektir.

- Zaman karmaşıklığı: O(n log n)
- Ek bellek karmaşıklığı: O(n)

### 2. Greedy Algorithm

Merge Sort ile sıralanan sorular sırayla incelenerek
kalan sınav süresine sığan sorular seçilecektir.

Süre sınırına sığmayan bir soru atlanacak ve diğer
soruların incelenmesine devam edilecektir.

- Seçim aşamasının zaman karmaşıklığı: O(n)
- Sıralama dahil zaman karmaşıklığı: O(n log n)
- Sıralama dahil ek bellek karmaşıklığı: O(n)

Greedy yaklaşımı her durumda optimal sonucu garanti etmez.

### 3. 0/1 Knapsack — Dynamic Programming

Dinamik programlama yaklaşımı kullanılarak sınav süresi
sınırını aşmadan toplam eğitsel değeri maksimum yapan
soru paketi bulunacaktır.

Dinamik programlama tablosu oluşturulacak ve geri izleme
(backtracking) yöntemiyle seçilen sorular belirlenecektir.

- Zaman karmaşıklığı: O(nT)
- Bellek karmaşıklığı: O(nT)

Burada:

- n: Toplam soru sayısı
- T: Dakika cinsinden sınav süresi

Belirlenen problem kısıtları altında optimal çözüm
garanti edilmektedir.

## 📊 Algoritmaların Karşılaştırılması

| Özellik | Greedy + Merge Sort | 0/1 Knapsack |
|---|---|---|
| Yaklaşım | Açgözlü | Dinamik programlama |
| Optimal çözüm garantisi | Hayır | Evet |
| Zaman karmaşıklığı | O(n log n) | O(nT) |
| Bellek karmaşıklığı | O(n) | O(nT) |

## 🖥️ Kullanıcı Arayüzü

Streamlit kullanılarak geliştirilecek arayüzde kullanıcı:

- Soru havuzu oluşturabilecek.
- Soru bilgilerini girebilecek.
- Eklenen soruları görüntüleyebilecek.
- Sınav süresini belirleyebilecek.
- Her iki algoritmayı çalıştırabilecek.
- Oluşturulan soru paketlerini karşılaştırabilecek.
- Seçilen soruları ve performans metriklerini inceleyebilecek.

## 🔄 Uygulama Akışı

```mermaid
flowchart TD
    A[Kullanıcı] --> B[Soru Giriş Ekranı]
    B --> C[Soru Havuzu ve Sınav Süresi]
    C --> D[Merge Sort]
    C --> E[0/1 Knapsack]
    D --> F[Greedy Seçimi]
    E --> G[Geri İzleme]
    F --> H[Sonuç Karşılaştırma Ekranı]
    G --> H
    H --> I[Performans Analizi]
```

## 📈 Deneysel Performans Analizi

Algoritmalar farklı büyüklüklerdeki aynı soru havuzları
ve aynı sınav süresi sınırları kullanılarak test edilecektir.

Karşılaştırma kriterleri:

- Algoritmanın çalışma süresi
- Bellek kullanımı
- Toplam eğitsel değer
- Toplam kullanılan sınav süresi
- Seçilen soru sayısı
- Greedy sonucunun optimal sonuçtan yüzde uzaklığı

Greedy algoritmasının çalışma süresine Merge Sort,
Knapsack algoritmasının çalışma süresine ise geri izleme
işlemi dahil edilecektir.

Deneyler tekrarlı olarak gerçekleştirilecek ve elde edilen
sonuçlar tablo ve grafiklerle sunulacaktır.

## 🛠️ Kullanılacak Teknolojiler

| Teknoloji | Kullanım Amacı |
|---|---|
| Python | Algoritmaların geliştirilmesi |
| Streamlit | Kullanıcı arayüzü |
| Pandas | Veri ve deney tabloları |
| Matplotlib | Deney grafikleri |
| time | Çalışma süresi ölçümü |
| tracemalloc | Bellek kullanımı ölçümü |
| Git | Versiyon kontrolü |
| GitHub | Ortak proje geliştirme |

## 📁 Planlanan Proje Dosya Yapısı

```text
exam-question-optimizer/
│
├── algorithms/
│   ├── __init__.py
│   ├── merge_sort.py
│   ├── greedy.py
│   └── knapsack.py
│
├── ui/
│   ├── __init__.py
│   ├── question_input.py
│   └── results.py
│
├── data/
│   └── sample_questions.json
│
├── experiments/
│   ├── generate_data.py
│   ├── benchmark.py
│   └── visualize.py
│
├── tests/
│   ├── test_merge_sort.py
│   ├── test_greedy.py
│   └── test_knapsack.py
│
├── docs/
│   ├── report.pdf
│   └── presentation.pptx
│
├── models.py
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 👥 Proje Ekibi ve Görev Dağılımı

### Zeynep

- 0/1 Knapsack algoritmasının geliştirilmesi
- Dinamik programlama tablosunun oluşturulması
- Geri izleme ile seçilen soruların belirlenmesi
- Knapsack algoritmasının doğruluk testleri
- Streamlit sonuç karşılaştırma ekranı
- Karşılaştırma metriklerinin hesaplanması
- Deney ve performans ölçüm kodunun geliştirilmesi
- Çalışma süresi ve bellek ölçümlerinin gerçekleştirilmesi
- Deney sonuçlarının kaydedilmesi
- Dinamik programlama karmaşıklık analizi
- İlgili rapor bölümlerinin hazırlanması
- Sunum slaytlarının birleştirilmesi

### Sude

- Merge Sort algoritmasının geliştirilmesi
- Greedy algoritmasının geliştirilmesi
- Ortak soru veri modelinin hazırlanması
- Merge Sort ve Greedy doğruluk testleri
- Streamlit soru giriş ekranı
- Kullanıcı girdilerinin doğrulanması
- Örnek soru havuzlarının hazırlanması
- Deney verilerinin üretilmesi
- Deney grafiklerinin oluşturulması
- Merge Sort ve Greedy karmaşıklık analizi
- İlgili rapor bölümlerinin hazırlanması
- Arayüzün ve raporun birleştirilmesi

### Ortak Sorumluluklar

- Proje kapsamının belirlenmesi
- Ortak veri modelinin kararlaştırılması
- Algoritmaların uygulamaya entegre edilmesi
- Doğruluk ve entegrasyon testleri
- Deney sonuçlarının yorumlanması
- Raporun sonuç bölümünün hazırlanması
- Son teslim kontrolleri
- Proje sunumu ve demo

## 📅 Proje Takvimi

| Tarih | Zeynep | Sude |
|---|---|---|
| 1–5 Aralık | Knapsack ve geri izleme | Merge Sort ve Greedy |
| 6–9 Aralık | DP testleri | Greedy testleri ve örnek veriler |
| 10–14 Aralık | Sonuç karşılaştırma ekranı | Soru giriş ekranı ve entegrasyon |
| 15–18 Aralık | Performans ölçümleri | Deney verileri ve grafikler |
| 19–21 Aralık | Rapor bölümleri ve sunum | Rapor bölümleri ve raporun birleştirilmesi |
| 22–23 Aralık | Son kontroller ve prova | Son kontroller ve prova |
| 24 Aralık | Proje sunumu | Proje sunumu |


## ⚙️ Kurulum ve Çalıştırma

Proje şu anda geliştirme aşamasındadır.

Kurulum ve çalıştırma talimatları, uygulamanın ilk
çalışan sürümü tamamlandığında eklenecektir.

## 📌 Proje Durumu

🚧 Geliştirme aşamasında (In Development)

- Proje tamamlanma hedefi: 21 Aralık 2026
- Son kontroller ve prova: 22–23 Aralık 2026
- Proje sunumu: 24 Aralık 2026

---

**Algoritmalar Dersi Projesi — 2026**

Developed by Zeynep & Sude
