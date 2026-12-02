# FENG497 Açık Deniz Rüzgâr Enerjisi

Proje, Aliağa–Çandarlı’da IEA 15 MW referans türbinleriyle kurulabilecek bir açık deniz rüzgâr çiftliğinin masa başı fizibilitesini inceler. Çalışma türbin ve temel tasarımını, enerji üretimini, lojistik ve maliyeti, ayrıca enerji depolamayı kapsar.

## Python aracı

- `main.py`, proje verilerini okur ve ekipten gelen üretim, temel, liman, maliyet ve depolama sonuçlarını terminalde bir tabloda gösterir.
- `project_data.json`, girdileri ve ekip sonuçlarını değer, birim, kaynak ve durum bilgileriyle saklar.
- Araç, geçici senaryonun kurulu gücünü ve net kapasite faktörünü hesaplar. Birim veya senaryo uyuşmazlığında hesaplamayı atlar ve nedenini gösterir.
- Eksik ekip verileri için **Veri bekleniyor** mesajı ve beklenen kişinin adı gösterilir.

## Çalıştırma

Proje kök dizininde şu komutu çalıştır:

```bash
python main.py
```

Python’un standart kütüphanesi yeterlidir. Harici Python kütüphanesi gerekmez.

## Mevcut durum

Saha ve referans türbin seçildi. Python aracının ilk sürümü çalışıyor. Nihai ekip verileri bekleniyor. Streamlit panosu planlanan çalışma olarak duruyor.

- [Proje durumu](docs/PROJECT_STATUS.md)
- [Veri takibi](docs/DATA_TRACKING.md)
- [Proje kararları](docs/DECISIONS.md)
- [Pano bağlantı kılavuzu](docs/DASHBOARD_GUIDE.md)
