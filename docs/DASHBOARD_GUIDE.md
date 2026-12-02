# Pano bağlantı kılavuzu

## Fonksiyonları kullanma

- `load_data()`, `main.py` yanındaki JSON’u UTF-8 ile okuyup sözlük döndürür.
- `build_summary(data)`, ekip sonuçlarını ve araç hesaplarını 23 sözlük içeren bir listede toplar.
- Proje kökündeki başka bir Python dosyasında şu kullanım yeterlidir. İçe aktarma terminal tablosunu çalıştırmaz.

```python
from main import load_data, build_summary

results = build_summary(load_data())
```

## Sonuç yapısı

Her sözlükte `name`, `value`, `unit`, `status`, `source` ve `expected_from` bulunur.
Birim gerekmeyen ve beklenen kişi bulunmayan alanlar `None` olabilir. Örnek bir sonuç aşağıdadır.

```python
{"name": "Hesaplanan kurulu güç", "value": 300, "unit": "MW",
 "status": "provisional_tool_calculation", "source": "Python aracı",
 "expected_from": None}
```

## Durumları gösterme

- `missing` için **Veri bekleniyor** ve `expected_from` gösterilir. Eksik değer listede `None` kalır.
- `provisional`, `team_preliminary_calculation` ve `provisional_tool_calculation` geçicidir. Son ikisi sırasıyla ekipten ve araçtan gelen hesapları belirtir.
- `confirmed` kesinleşmiş veriyi, `published_reference` yayımlanmış türbin referansını belirtir. Ön ve nihai sonuçlar kendi adlarıyla gösterilir.
- `invalid_` ile başlayan durumlarda **Hesaplanmadı** ve hata nedeni gösterilir. Durum kontrolü, boş değer gösteriminden önce yapılır.
- `invalid_turbine_power_unit`, `invalid_energy_unit`, `invalid_preliminary_power_unit` sırasıyla türbin gücünün MW, üretimin GWh/year, ön kurulu gücün MW olmasını gerektirir.
- `invalid_nonpositive_capacity`, `invalid_scenario_name`, `invalid_scenario_capacity` sırasıyla pozitif güç, aynı senaryo adı ve uyumlu kurulu güç gerektirir. Mesajlar mevcut `main()` içinde bulunur.

## Veri güncelleme ve sorumluluklar

- Yeni ekip teslimleri `project_data.json` üzerinden değer, birim, durum ve gerçek kaynak birlikte güncellenerek aktarılır. Sonuç listesi yeniden okunup oluşturulur.
- Nihai alanlar teslim gelene kadar `null` kalır. Geçici sonuçlar nihai alanlara otomatik aktarılmaz.
- Yiğit’in aracı veriyi birleştirir, birim ve senaryo uyumunu kontrol eder, mevcut iki basit hesabı yapar.
- Efe, sonuç listesini panoda sunar ve durum açıklamalarını gösterir. Mevcut hesapların panoda tekrar yazılmasına gerek yoktur.
- Ayrıntılı üretim, temel, maliyet ve depolama sonuçlarını ilgili ekip üyeleri sağlar.
