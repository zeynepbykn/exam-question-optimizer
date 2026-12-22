# Exam Question Optimizer

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/Status-Teslim%20S%C3%BCr%C3%BCm%C3%BC-green)


## Teslim sürümünü açma

1. Python 3.13 ve PostgreSQL kurulumunu tamamlayın.
2. Aşağıdaki Kurulum ve Çalıştırma bölümündeki komutlarla `.venv` ortamını ve veritabanını hazırlayın.
3. `.streamlit/secrets.toml.example` dosyasını `.streamlit/secrets.toml` adıyla kopyalayıp kendi PostgreSQL bağlantınızı yazın.
4. `calistir.bat` dosyasını açın veya `.venv\Scripts\python -m streamlit run app.py` komutunu çalıştırın.
5. Giriş ekranında Kayıt ol ile hesap oluşturun. Her hesabın kişisel havuzu başlangıçta boştur. **Karşılaştır → Hazır deney paketleri** ile veritabanına soru eklemeden 100, 1.000 veya 10.000 soruluk demo çalıştırılabilir.

Mevcut bir bilgisayara ait `.venv` klasörü taşınmaz; yeni bilgisayarda yeniden oluşturulur.
`requirements-lock.txt`, son kontrolde kullanılan paket sürümlerini kaydeder.
`requirements.txt` ise doğrudan bağımlılıkların desteklenen sürüm aralıklarını içerir.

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
karşılaştırılmaktadır.

Uygulama, Python programlama dili ve Streamlit kullanıcı
arayüzü kullanılarak geliştirilmiştir.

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
| Course code | Sorunun ait olduğu dersin kodu, örneğin BMT317 |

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
büyükten küçüğe sıralanır.

Sıralama algoritması hazır sıralama fonksiyonları
kullanılmadan kodlanmıştır.

- Zaman karmaşıklığı: O(n log n)
- Ek bellek karmaşıklığı: O(n)

### 2. Greedy Algorithm

Merge Sort ile sıralanan sorular sırayla incelenerek
kalan sınav süresine sığan sorular seçilir.

Süre sınırına sığmayan soru atlanır ve diğer sorular incelenmeye devam edilir.

- Seçim aşamasının zaman karmaşıklığı: O(n)
- Sıralama dahil zaman karmaşıklığı: O(n log n)
- Sıralama dahil ek bellek karmaşıklığı: O(n)

Greedy yaklaşımı her durumda optimal sonucu garanti etmez.

### 3. 0/1 Knapsack — Dynamic Programming

Dinamik programlama yaklaşımı kullanılarak sınav süresi
sınırını aşmadan toplam eğitsel değeri maksimum yapan
soru paketi bulunur.

Dinamik programlama tablosu oluşturulur ve geri izleme (backtracking) yöntemiyle seçilen sorular belirlenir.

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

Streamlit arayüzünde kullanıcı:

- Soru havuzu oluşturabilir.
- Soru bilgilerini girebilir.
- Eklenen soruları görüntüleyebilir.
- Sınav süresini belirleyebilir.
- Her iki algoritmayı çalıştırabilir.
- Oluşturulan soru paketlerini karşılaştırabilir.
- Seçilen soruları ve performans metriklerini inceleyebilir.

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
ve aynı sınav süresi sınırları kullanılarak test edilmiştir.

Karşılaştırma kriterleri:

- Algoritmanın çalışma süresi
- Bellek kullanımı
- Toplam eğitsel değer
- Toplam kullanılan sınav süresi
- Seçilen soru sayısı
- Greedy sonucunun optimal sonuçtan yüzde uzaklığı

Greedy algoritmasının çalışma süresine Merge Sort,
Knapsack algoritmasının çalışma süresine ise geri izleme
işlemi dahildir.

Deneyler tekrarlı olarak gerçekleştirilmiş, sonuçlar tablo ve grafiklerle sunulmuştur.

### Soru havuzları ve deney koşulları

`data/sample_questions.json`, uygulama demosu ve elle kontrol edilebilen
örnekler için hazırlanmış 20 özgün sınav sorusu içerir. Çözüm süreleri
dakika cinsinden tahmindir. Eğitsel değerler aşağıdaki ortak ölçeğe göre
verilmiştir. Algoritma uygulama, çözümü açıklama ve yöntemleri karşılaştırma
becerileri sınavın öğrenme hedefleri olarak kabul edilmiştir.

| Ölçüt | Puan aralığı | Değerlendirme |
|---|---|---|
| Konunun önemi | 1–4 | Öğrenme hedefleriyle ilişkisinin gücü |
| Beceriyi uygulama | 0–3 | Hatırlama, adım uygulama, algoritma veya analiz üretme |
| Cevabın gösterdiği bilgi | 0–3 | Öğrencinin düşüncesini, gerekçesini ve sınır durumlarını göstermesi |

Bu puanlar proje için yapılmış gerekçeli değerlendirmelerdir. Süre tahminleri
ve puanlar öğrenci uygulamalarıyla henüz ölçülmemiştir.

| Soru | Önem | Uygulama | Bilgi | Toplam değer | Gerekçe |
|---|---|---|---|---|---|
| S01 | 3 | 1 | 2 | 6 | Temel dizi dolaşımını kısa bir uygulamayla gösterir. |
| S02 | 4 | 2 | 2 | 8 | Dizi tarama ve en büyük değeri izleme becerisini ölçer. |
| S03 | 4 | 2 | 2 | 8 | İkili aramanın adımlarını uygulamayı ölçer. |
| S04 | 4 | 2 | 3 | 9 | Bölme ve birleştirme adımlarıyla karmaşıklık gerekçesini birlikte ister. |
| S05 | 4 | 3 | 3 | 10 | Greedy seçimini daha iyi bir paketle karşılaştırıp nedenini açıklatır. |
| S06 | 4 | 3 | 3 | 10 | DP tablosunu üretme ve geri izlemeyi birlikte ölçer. |
| S07 | 4 | 2 | 2 | 8 | Koşullu sayma algoritması ve boş dizi durumunu kapsar. |
| S08 | 4 | 2 | 2 | 8 | Doğrusal aramayı ve bulunamama durumunu uygulatır. |
| S09 | 4 | 2 | 2 | 8 | Başarısız aramada aralık daraltma ve sonlanmayı izletir. |
| S10 | 4 | 3 | 3 | 10 | Birleştirme algoritması ve eşit elemanların sırası için gerekçe ister. |
| S11 | 4 | 2 | 3 | 9 | Bağıntıdan hareketle seviye ve iş miktarı açıklamasını ölçer. |
| S12 | 4 | 2 | 2 | 8 | Tek ve iç içe döngülerin işlem sayılarını karşılaştırır. |
| S13 | 4 | 2 | 2 | 8 | Greedy seçimi, kalan süre ve atlama işlemlerini uygulatır. |
| S14 | 4 | 3 | 3 | 10 | Eşit oranlarda başlangıç sırasının sonuç üzerindeki etkisini analiz ettirir. |
| S15 | 4 | 3 | 3 | 10 | DP durumu, geçişi ve sınır koşulları için gerekçe ister. |
| S16 | 4 | 2 | 2 | 8 | Her sorunun en fazla bir kez seçilmesi kuralını uygulatır. |
| S17 | 4 | 2 | 2 | 8 | Verilmiş bir DP tablosundan seçimleri geri bulmayı ölçer. |
| S18 | 4 | 2 | 3 | 9 | Tablo boyutuyla zaman ve bellek artışını ilişkilendirir. |
| S19 | 3 | 2 | 2 | 7 | Yüzde sapma hesabını ve yorumunu ölçer. |
| S20 | 4 | 3 | 3 | 10 | Karşılaştırılabilir ve tekrarlanabilir deney tasarımı ister. |

`data/generated_questions.json`, performans deneyleri için üretilmiş
1.000 yapay kayıt içerir. Başlıklar "Deney sorusu 1" biçimindedir.
Süreler 1–20 dakika, değerler 1–10 aralığından bağımsız ve eşit olasılıkla
seçilen tam sayılardır. Konu etiketleri de rastgele seçilir.
`experiments/generate_data.py`, yerel bir rastgele sayı üreteci ve varsayılan
`seed=42` kullanır. Aynı Python ortamında aynı soru sayısı ve tohumla aynı
havuz tekrar üretilebilir.

Proje klasöründen örnek üretim komutu aşağıdadır. Soru sayısı değiştirilerek
100, 1.000, 5.000, 10.000 ve 50.000 kayıt hazırlanabilir. Her büyüklük için
farklı çıktı adı kullanılarak deney havuzları saklanır.

```shell
python -m experiments.generate_data --count 5000 --seed 42 --output data/questions_5000.json
```

Her karşılaştırmada Greedy ve Knapsack aynı soru havuzuyla, aynı sırada ve
aynı sınav süresi sınırıyla çalıştırılmalıdır. Kullanılan soru sayısı,
tohum, sınav süresi, Python sürümü, bilgisayar özellikleri ve tekrar sayısı
deney sonuçlarıyla birlikte kaydedilmelidir. Yapay verilerdeki çözüm kalitesi,
verilen sayısal değerlerin ne kadar iyi optimize edildiğini gösterir.
Gerçek soru havuzunun eğitsel değerlendirmesi 4+3+3 ölçeğine dayanır.

## 🛠️ Kullanılan Teknolojiler

| Teknoloji | Kullanım Amacı |
|---|---|
| Python | Algoritmaların geliştirilmesi |
| Streamlit | Kullanıcı arayüzü |
| PostgreSQL | Kullanıcı hesapları ve kalıcı soru havuzları |
| Psycopg | Python ile PostgreSQL bağlantısı |
| Argon2id | Kullanıcı parolalarının güvenli özetlenmesi |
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

Teslim sürümü Python 3.13.5 ile doğrulanmıştır. Python 3.13 ve çalışan bir PostgreSQL sunucusu önerilir.
Proje klasöründe Python ortamını hazırlayın.

```shell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-lock.txt
```

Yeni kurulumda PostgreSQL yöneticisiyle uygulamaya ait bir kullanıcı ve veritabanı oluşturun.
Bu komutlar PostgreSQL'in `bin` klasörü PATH üzerindeyken çalıştırılabilir.
`createuser` uygulamanın veritabanı parolasını etkileşimli olarak sorar.

```shell
createuser --host 127.0.0.1 --username postgres --login --no-superuser --no-createdb --no-createrole --pwprompt exam_optimizer_app
createdb --host 127.0.0.1 --username postgres --owner exam_optimizer_app --encoding UTF8 --template template0 exam_question_optimizer
```

`.streamlit/secrets.toml.example` dosyasını `.streamlit/secrets.toml` olarak
kopyalayın ve içindeki PostgreSQL uygulama parolasını ayarlayın. Bu yerel
dosya Git tarafından dışlanır. Bağlantı, alternatif olarak `DATABASE_URL`
ortam değişkeniyle verilebilir. Ortam değişkeni varsa önceliklidir.
Uygulama ilk bağlantıda tablolarını oluşturur.

```shell
.venv\Scripts\python -m streamlit run app.py
```

Kullanıcı giriş ekranındaki **Kayıt ol** seçeneğiyle hesap oluşturabilir.
Kullanıcı adı 3–40 karakterdir ve a–z, 0–9, alt çizgi içerebilir. Kullanıcı
adlarında büyük-küçük harf farkı gözetilmez. Parolalar 8–128 karakterdir ve
veritabanında Argon2id özetiyle saklanır. Girişten sonra kullanıcı kendi
sorularını ekleyip listeleyebilir. Çıkış yapıldığında oturum bilgileri
temizlenir. Sayfa yenilendiğinde yeniden giriş gerekebilir. Sorular yeniden
girişte PostgreSQL'den yüklenir ve uygulamanın kapanmasından etkilenmez.
Veritabanı bu kurulumda uygulamayı çalıştıran bilgisayarda bulunur.

Yeni soru girişinde ders kodu, soru metni ve konu zorunludur. Soru kimliği
UUID ile otomatik oluşturulur ve giriş ekranında istenmez. Aynı ders koduyla
birden fazla soru eklenebilir. Çözüm süresi pozitif tam sayı, eğitsel değer
1–10 arasında tam sayı olmalıdır. Sınav süresi sıfır olabilir. Örnek JSON
havuzları deney dosyaları olarak durur. Kullanıcı soruları PostgreSQL'deki
`questions`, hesaplar `app_users` tablosunda tutulur.

Sol menüde **Soru ekle**, **Soru havuzum** ve **Karşılaştır** sayfaları bulunur.
Her hesap yalnızca kendi soru havuzunu görür. Soru ekle sayfasında yeni soru
kaydedilir. Soru havuzum sayfasında ders kodu ve konu filtreleriyle veya
soru metninde aramayla kayıtlar daraltılır. Her sorunun yanındaki kutu
işaretlenip **Seçilenleri karşılaştırmaya ekle** düğmesine basılır.
Kutuları değiştirmek tek başına karşılaştırma listesini değiştirmez;
düğme, tüm işaretli sorularla karşılaştırma seçimini günceller. Filtrelerin
dışında kalan işaretlemeler ve menü geçişindeki taslaklar da korunur.
Havuz listesi sayfa başına 10 soru gösterir. Önceki ve Sonraki düğmeleriyle
geçiş yapılırken işaretlemeler korunur; filtre veya arama değişince ilk
sayfaya dönülür.
Seçimleri temizle düğmesi
yalnız aday seçimini sıfırlar, soruları silmez. Karşılaştır sayfasında aday
listesi ve sınav süresi gösterilir. İki algoritma yalnız işaretlenen aday
sorularla çalışır. Seçilmeyen sorular veritabanında kalır. Hiç soru
işaretlenmemişse karşılaştırma düğmesi kapalıdır. Aday seçimi oturuma aittir;
soru kayıtları kalıcıdır. Menü geçişlerinde aday seçimi ve sınav süresi
korunur, çıkış yapıldığında oturum seçimleri temizlenir. Ortak havuzdan
otomatik soru yüklenmez.

Karşılaştır sayfasındaki **Hazır deney paketleri** seçeneği 100, 1.000 veya
10.000 yapay soruyla ölçüm yapar. Paketler `seed=42` ile mevcut veri üretim
kodundan her çalıştırmada aynı şekilde oluşturulur; PostgreSQL'e yazılmaz.
İki algoritma aynı havuzu ve sınav sınırını kullanır. Deney ekranında süre
sınırı, büyük DP tablolarını sınırlamak için 0–180 dakikadır.
Beş çağrının ortanca çalışma süresi ve ayrı çağrıdaki `tracemalloc` tepe
Python belleği gösterilir. Bellek izlemesi süre tekrarlarında kapalıdır.
Toplam değerler, değer farkı, optimalden yüzde sapma ve seçilen paketler
birlikte gösterilir. Güncel Python sürümü ve işletim sistemi kaydedilir.
Ölçüm yeniden çalıştırılmadan girdi değişirse önceki sonuçlar gösterilmez.
Sonuçlar oturumda saklanır ve CSV olarak indirilebilir. Bu yeni ölçümler
rapordaki Linux referans CSV'sini değiştirmez. Performans paketlerinde
değerlerin eşit olması Greedy'nin her girdide optimal olduğunu göstermez.

İlk çalıştırmada mevcut `questions` tablosuna `course_code` alanı eklenir.
Eski sorular silinmez; ders kodları bilinmediği için ekranda “Belirtilmedi”
görünür. `Question.course_code` varsayılan olarak boş metindir. Böylece beş
alanla oluşturulan eski soru nesneleri, JSON havuzları ve benchmark kodu
çalışmaya devam eder. Ders kodu algoritmaların seçim hesabını değiştirmez.

Doğruluk testleri için aşağıdaki komutu kullanın.

```shell
.venv\Scripts\python -m unittest discover -s tests -v
```

Veritabanı ve giriş ekranı testleri için ayrı bir test veritabanı oluşturup
bağlantısını `TEST_DATABASE_URL` ortam değişkenine verin. Bu ayar yoksa bu
testler atlanır, algoritma ve parola testleri çalışır. Testler yalnızca
kendi oluşturdukları geçici hesapları ve bu hesapların sorularını temizler.

```shell
createdb --host 127.0.0.1 --username postgres --owner exam_optimizer_app --encoding UTF8 --template template0 exam_question_optimizer_test
```

PowerShell'de test bağlantısını belirledikten sonra aynı test komutunu
çalıştırabilirsiniz. Bağlantı bilgisini kod veya commit içinde saklamayın.

```powershell
$env:TEST_DATABASE_URL = "host=127.0.0.1 port=5432 dbname=exam_question_optimizer_test user=exam_optimizer_app password='POSTGRESQL_UYGULAMA_PAROLASI'"
.venv\Scripts\python -m unittest discover -s tests -v
```


### Arayüzde Merge Sort görünümü

**Kendi sorularım** ve **Hazır deney paketleri** modlarında karşılaştırma
çalıştırıldığında, sonuçların üstünde başlangıç sırası ve Merge Sort sırası
yan yana gösterilir. Tabloların her birinde ilk 10 kayıt görünür; algoritma
havuzun tamamını sıralar. Sağdaki ilk 10 kayıt, havuzun en yüksek oranlı
sorularıdır; soldaki ilk 10 kaydın kendi içinde sıralanmış hali değildir.
Sorular değer/süre oranına göre büyükten küçüğe sıralanır. Merge Sort sıra
üretir, Greedy ise bu sırayla süreye sığan soruları seçer.

Sıralama önizlemesi performans ölçümlerinden sonra hazırlanır. Önizleme
çizimi ve bu görünüm için yapılan ek sıralama, raporlanan süre/bellek
ölçümlerine dahil değildir. Greedy'nin kendi içindeki Merge Sort ölçüme dahildir.

### Hazır işlevlerin kullanım gerekçesi

Merge Sort'un bölme/birleştirme mantığı, Greedy seçimi ve Knapsack'ın DP
tablosu ile geri izlemesi proje kodunda uygulanmıştır. Soru sıralaması için
hazır `sorted` veya `list.sort` kullanılmaz. Streamlit ekranı oluşturur;
Psycopg PostgreSQL erişimini, Argon2id parola saklamayı sağlar. Standart
`random.Random` deney verisini üretir, `perf_counter` süreyi ölçer,
`tracemalloc` Python bellek ayırmalarını izler, `statistics.median` beş
tekrarın ortancasını alır. `csv`, `json` ve veri sınıfları dosya/veri
taşıma işlerini yapar. Bu yardımcılar soru seçme algoritmalarının yerine geçmez.

## 📌 Proje Durumu

Teslim sürümü hazırlanmıştır. Son kontrolün kapsamı ve sonuçları `docs/teslim_kontrolu.json` dosyasındadır.

- Güncel kaynak kodu, testler, deney verileri, grafikler ve Colab defteri birlikte teslim edilir.
- Kişisel PostgreSQL bağlantı dosyası ve Python ortamı teslim paketine dahil değildir.
- Rapor ve varsa sunum dosyası, kodların yanında ayrıca teslim edilmelidir.

---

**Algoritmalar Dersi Projesi — 2026**

Developed by Zeynep & Sude
