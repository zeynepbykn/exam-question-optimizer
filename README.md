# exam-question-optimizer
Python ve Streamlit kullanılarak; Merge Sort , Greedy ve 0/1 Knapsack (0/1) algoritmalarından yararlanan bir sınav sorusu seçme ve optimizasyon sistemi.
# Exam Question Optimizer

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)

## Proje Hakkında

Exam Question Optimizer, Algoritmalar dersi kapsamında
geliştirilen bir sınav sorusu seçme ve optimizasyon
uygulamasıdır.

Projenin amacı, belirli bir sınav süresi içerisinde
toplam eğitsel değeri mümkün olduğunca yüksek olan
bir soru paketi oluşturmaktır.

Projede Greedy ve Dynamic Programming yaklaşımları
aynı problem üzerinde uygulanarak doğruluk, çalışma
süresi, bellek kullanımı ve çözüm kalitesi açısından
karşılaştırılacaktır.

## Problem Tanımı

Her soru aşağıdaki özelliklere sahiptir:

- Benzersiz soru ID'si
- Soru başlığı
- Tahmini çözüm süresi (dakika)
- Eğitsel değer
- Konu bilgisi

Kullanıcı tarafından belirlenen toplam sınav süresi
aşılmadan, toplam eğitsel değeri yüksek olan bir soru
paketinin oluşturulması hedeflenmektedir.

Her soru en fazla bir kez seçilebilir.
Süre ve değer pozitif tam sayılardır.

## Kullanılan Algoritmalar

### 1. Merge Sort

Soruları eğitsel değer / çözüm süresi oranına göre
büyükten küçüğe sıralamak için kullanılacaktır.

- Zaman karmaşıklığı: O(n log n)
- Ek bellek karmaşıklığı: O(n)

### 2. Greedy Algorithm

Merge Sort ile sıralanan sorular arasından kalan
sınav süresine sığan sorular seçilecektir.

- Seçim aşaması: O(n)
- Sıralama dahil zaman karmaşıklığı: O(n log n)
- Ek bellek karmaşıklığı: O(n)

Greedy yaklaşımı her durumda optimal sonucu
garanti etmez.

### 3. 0/1 Knapsack

Dinamik programlama kullanılarak süre sınırını
aşmadan toplam eğitsel değeri maksimum yapan
soru paketi bulunacaktır.

Seçilen sorular geri izleme yöntemiyle belirlenecektir.

- Zaman karmaşıklığı: O(nT)
- Bellek karmaşıklığı: O(nT)

Burada n soru sayısını, T ise dakika cinsinden
toplam sınav süresini ifade etmektedir.

## Planlanan Özellikler

- [ ] Kullanıcı tarafından soru havuzu oluşturma
- [ ] Soru girişlerinin doğrulanması
- [ ] Sınav süresinin belirlenmesi
- [ ] Merge Sort algoritmasının uygulanması
- [ ] Greedy ile soru paketi oluşturma
- [ ] 0/1 Knapsack ile optimal paket oluşturma
- [ ] Seçilen soruların listelenmesi
- [ ] Algoritma sonuçlarının karşılaştırılması
- [ ] Çalışma süresi ve bellek analizi
- [ ] Deney sonuçlarının grafiklerle gösterilmesi
- [ ] Streamlit kullanıcı arayüzü

## Kullanılacak Teknolojiler

- Python
- Streamlit
- Pandas
- Matplotlib
- Git ve GitHub

## Performans Analizi

Algoritmalar farklı büyüklüklerdeki aynı soru
havuzları üzerinde test edilecektir.

Karşılaştırma kriterleri:

- Toplam eğitsel değer
- Toplam kullanılan süre
- Seçilen soru sayısı
- Algoritmanın çalışma süresi
- Bellek kullanımı
- Greedy sonucunun optimal sonuçtan yüzde uzaklığı

## Proje Ekibi

### Zeynep

- Merge Sort algoritması
- Greedy algoritması
- Soru giriş ekranı
- Veri doğrulama
- Deney verilerinin hazırlanması
- Deney grafiklerinin oluşturulması

### Zyepın

- 0/1 Knapsack algoritması
- Dinamik programlama ve geri izleme
- Sonuç karşılaştırma ekranı
- Performans ölçümleri
- Karşılaştırma metrikleri

## Proje Takvimi

| Tarih | Hedef |
|---|---|
| 1-5 Aralık | Algoritmaların geliştirilmesi |
| 6-9 Aralık | Testler ve doğruluk kontrolleri |
| 10-14 Aralık | Streamlit arayüzü ve entegrasyon |
| 15-18 Aralık | Deneyler ve performans analizi |
| 19-21 Aralık | Rapor ve sunum hazırlığı |
| 22-23 Aralık | Son kontroller ve prova |
| 24 Aralık | Proje sunumu |

## Proje Durumu

Proje geliştirme aşamasındadır.
Kurulum ve çalıştırma talimatları, uygulamanın
ilk çalışan sürümü tamamlandığında eklenecektir.

---

Algoritmalar Dersi Projesi | 2026
