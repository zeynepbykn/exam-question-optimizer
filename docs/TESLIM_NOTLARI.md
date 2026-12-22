# Teslim sürümü

Proje: Sınav Sorusu Optimize Edici

Hazırlayanlar: Sude Özbay ve Zeynep Baykan

Kaynak kodu: https://github.com/zeynepbykn/exam-question-optimizer

## Son görünüm

- Kişisel soru havuzu kullanıcı hesabına bağlı olarak PostgreSQL'de saklanır.
- Soru ekle, Soru havuzum ve Karşılaştır menüleri ayrıdır; havuz 10 soruluk sayfalara ayrılır.
- Kendi sorularım ve Hazır deney paketleri modlarında Merge Sort öncesi/sonrası sıralaması gösterilir.
- Sıralama görünümünde başlık, kısa açıklama ve iki tablo bulunur. Alt açıklama, Böl ve Yönet kutusu ve mavi bilgi kutusu kaldırılmıştır.
- Önizlemeler ilk 10 kaydı gösterir; Merge Sort havuzun tamamını sıralar.
- Hazır paketler 100, 1.000 ve 10.000 sorudur. Süre, tepe Python belleği, toplam değer ve optimalden sapma gösterilir; sonuç CSV olarak indirilebilir.

## Son doğrulama

Python 3.13.5 ile ayrı PostgreSQL test veritabanında **48 test çalıştırıldı; 48'i geçti, atlanan test yoktur.** Ayrıca 32 Python dosyasının sözdizimi kontrol edildi. Kontrol kaydı `docs/teslim_kontrolu.json` dosyasındadır.

## Kurulum ve gösterim

Kurulum adımları `README.md` dosyasındadır. İlk kurulumda Python ortamını ve PostgreSQL veritabanını oluşturup `.streamlit/secrets.toml.example` üzerinden kendi bağlantınızı hazırlayın. Daha sonra `calistir.bat` veya `.venv\Scripts\python -m streamlit run app.py` ile uygulamayı açın.

Yeni veritabanındaki ilk kullanıcı Kayıt ol ekranından hesap oluşturur. Kişisel soru havuzu başlangıçta boştur. Karşılaştır → Hazır deney paketleri ile elle soru eklemeden gösterim yapılabilir. Önceki bilgisayarın demo hesapları ve kişisel soruları taşınmaz.

## Deney dosyaları

- `data/sample_questions.json`: 4+3+3 değerlendirmesiyle hazırlanmış 20 örnek soru.
- `data/generated_questions.json`: 1.000 yapay deney sorusu.
- `experiments/results/benchmark_reference.csv`: rapordaki Linux referans ölçümleri.
- `experiments/figures/`: dört deney grafiği.
- `experiments/deney_grafikleri.ipynb`: Colab grafik defteri.
- `python -m experiments.benchmark`: yeni ölçümleri `benchmark_results.csv` olarak oluşturur.
- `python -m experiments.time_limit_sweep`: 1.000 soru için 30, 60 ve 120 dakika sınırındaki ölçümleri terminale yazar.

Yeni ölçümler mevcut referans CSV'sinin yerine geçirilmez. Çalışma süreleri kullanılan bilgisayara ve sistem yüküne göre değişebilir. Bellek değeri, tracemalloc ile izlenen tepe Python belleğidir.

## Teslim içeriği

ZIP dosyası kaynak kodunu, testleri, kurulum dosyalarını, verileri, grafikleri ve Colab defterini içerir. Rapor ZIP içinde ayrı bir klasörde sunulur. Sunum dosyası bu kod paketinin parçası değildir.

Python ortamı (`.venv`), Git geçmişi (`.git`), yerel PostgreSQL veritabanı ve kişisel bağlantı şifresi teslim ZIP'ine dahil değildir. Yeni bilgisayarda README'deki kurulum yapılmalıdır.
