# Proje kararları

## Belgelenen kararlar

| Karar | Gerekçe | Dayanak |
| --- | --- | --- |
| Çalışma sahası Aliağa–Çandarlı (I1). | Dört hücre içinde 83,6/100 ile ilk sırada. Rüzgâr güç yoğunluğu en yüksek, ortak limandan deniz rotası en kısa. | `FENG497_Aliaga_Site_Selection_Revised.pdf` |
| Foça yedek saha olarak askıda. | Hücre merkezi, 2017 yönetim planında kullanılan koruma sınırının içinde. | `FENG497_Aliaga_Site_Selection_Revised.pdf` |
| Ortak türbin referansı IEA 15 MW ve referans tahrik tipi doğrudan tahrik. | Yayımlanmış boyut, kütle ve performans verileri ekip hesaplarına ortak temel sağlıyor. | `FENG497_Aliaga_Site_Selection_Revised.pdf`, `Türbin seçimi ve FMEA(pdf)(AYBARS).pdf` |
| Sonuçlar Python aracında birleştirilip Streamlit panosunda gösterilecek. | Çalışma planı, hesap ve pano için aynı ekip çıktılarını kullanmayı öngörüyor. | `Offshore_Wind_Project_Work_Plan.pdf` |

## Yazılım kararları

- **Python ve JSON.** Python, basit hesapları ve terminal tablosunu tek dosyada tutmaya elverişli. JSON, ekip verilerini Python kodundan bağımsız güncellemeyi ve birim, kaynak, durum bilgilerini saklamayı kolaylaştırıyor.
- **Mevcut kapsam.** Yerel veri dosyası, standart Python kütüphanesi ve basit fonksiyonlar bugünkü ihtiyaçları karşılıyor. Veritabanı, harici kütüphane ve ek mimari katmanlar bu aşamada kurulum ve bakım yükü getirir.
- **Ekip sonuçları.** Üretim, maliyet, temel ve depolama hesaplarının sorumluluğu ilgili ekip üyelerinde. Araç kurulu gücü ve net kapasite faktörünü hesaplayıp ekip sonuçlarıyla karşılaştırıyor ve birim ile senaryo uyumunu kontrol ediyor.
- **Geçici ve nihai veriler.** Ön sonuçlar geçici senaryonun varsayımlarına bağlı. Nihai alanlar teslim gelene kadar boş kalır. Böylece ön sonuçlar yanlışlıkla kesin değer olarak kullanılmaz.

## Kesinleşmemiş kararlar

- **Türbin sayısı ve yerleşim.** 20 türbin ve 5D × 8D aralık bir ön senaryo. Tam saha ve kablo koridorunun derinliği, deniz trafiği, koruma sınırları ve deniz yetki alanı kontrol edilecek.
- **Temel tipi.** Hücre ortalamasında jacket geçici tercih. Türbin konumundaki derinlik, zemin ve yükler doğrulanınca temel tipi değerlendirilecek.
- **Ortak üretim girdileri.** Güç eğrisinin sürümü, kesin kayıplar ve nihai üretim senaryosu teyit bekliyor.
- **Liman ve şebeke.** İDÇ ilk lojistik tercih, Nemport alternatif. Liman kapasitesi, kıyıya çıkış ve şebeke bağlantısı kesinleşmedi.
- **Depolama.** Batarya boyutlandırması planlandı. Teslim hedefi, üretim profili ve batarya varsayımları belirlenmeden kapasite kesinleşmeyecek.

Açık kararların dayanağı `FENG497_Aliaga_Site_Selection_Revised.pdf` ve `Team_Data_Summary_EN(ECE_COLAK).pdf`.
