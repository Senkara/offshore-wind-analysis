# Veri takibi

## Mevcut girdiler ve sonuçlar

| Veri | Değer ve birim | Durum | Kaynak dosyası |
| --- | --- | --- | --- |
| Seçilen referans hücre merkezi | 38,88000° K, 26,88000° D | Kesin saha kararı. Türbin konumları bekleniyor. | `FENG497_Aliaga_Site_Selection_Revised.pdf` |
| Küçük Ada rüzgârı | 41 m’de 8,066 m/s ortalama. Weibull uyumu: k = 2,06 (birimsiz), c = 9,10 m/s. | Ölçüme dayalı. Weibull parametreleri ölçümden türetilmiş. | `Türbin_seçimi_excel(AYBARS).xlsx` (Temiz vd., 2026) |
| Göbek yüksekliğinde rüzgâr | 150 m’de 8,60 m/s ortalama, k = 2,06, c = 9,70 m/s. Atlas ortalaması 8,79 m/s. | İlk değerler 41 m ölçümünden ekstrapolasyon. Atlas değeri model çıktısı. | `Team_Data_Summary_EN(ECE_COLAK).pdf` (Temiz vd., Global Wind Atlas 4) |
| Derinlik | Seçilen hücrede ortalama 57,3 m, aralık 32,1–72,6 m. ALISWR istasyonunda 76 m. | Hücre istatistiği EMODnet modelinden hesaplanmış. İstasyon değeri ayrı bir noktaya ait. | `FENG497_Aliaga_Site_Selection_Revised.pdf`, `Türbin_seçimi_excel(AYBARS).xlsx` |
| Türbin, boyut ve kütle | 15 MW, rotor çapı 240 m, göbek yüksekliği 150 m, kanat 117 m ve 65,25 t/adet. Rotor ve nasel toplamı 1.016,638 t. | Yayımlanmış referans değerler. Toplam kütle bileşenlerden hesaplanmış. | `Türbin seçimi ve FMEA(pdf)(AYBARS).pdf` (Gaertner vd., 2020) |
| Güç eğrisi ve hava yoğunluğu | Rüzgâr hızı m/s, elektrik gücü kW. Eğri 1 m/s adımlı. Yoğunluk 1,225 kg/m³. | Eğri referans tablodan enterpole edilmiş, sürümü teyit bekliyor. Yoğunluk standart varsayım. | `Team_Data_Summary_EN(ECE_COLAK).pdf` (IEA-15-240-RWT, Rotor Performance) |
| Türbin sayısı ve kayıplar | 20 türbin, 300 MW, %15,5 toplam kayıp. | Türbin sayısı geçici öneri. Kayıp literatüre dayalı senaryo girdisi. | `Team_Data_Summary_EN(ECE_COLAK).pdf` (NREL 2024 maliyet incelemesi) |
| Yıllık üretim ve kapasite faktörü | Türbin başına brüt/net 66,8/56,4 GWh/yıl. Çiftlikte 1.336/1.128 GWh/yıl. Brüt/net kapasite faktörü %50,8/%42,9. | Hesaplanmış ön sonuçlar. Çiftlik değerleri 20 türbin varsayımına bağlı. | `Team_Data_Summary_EN(ECE_COLAK).pdf` |
| Liman rotası ve örnek taşıma bedeli | Aliağa için tek yön 13,3 km. Örnek gidiş-dönüş 1,44 saat ve 1.797 EUR. | JSON’da yalnızca hesaplanmış rota var. Örnek süre ve bedel saha raporunda yer alıyor. | `FENG497_Aliaga_Site_Selection_Revised.pdf` |

## Beklenen girdiler

`project_data.json` dosyasında onaylı türbin sayısı, nihai brüt ve net üretim, brüt ve net kapasite faktörü, toplam kayıp oranı ve kesit modülü şu an boş. Eksik ekip kayıtlarında değer ve kaynak `null`, durum `missing` olarak tutulur. Veri teslim edilene kadar yalnızca kimden beklendiği belirtilir.

| Girdi | Kimden | Ne için gerekli |
| --- | --- | --- |
| Onaylı türbin sayısı, kullanılacak güç eğrisi sürümü ve kesin brüt/net üretim (JSON’da `GWh/year`), brüt/net kapasite faktörü (%) ve toplam kayıp oranı (%) | Ekip, Bora Aybars ve Ece | Kesin üretim ve kapasite faktörünü izlemek, LCOE ve panoda aynı net üretimi kullanmak. |
| Saatlik üretim (MW veya MWh/zaman adımı) ya da belgelenmiş düşük üretim senaryosu, teslim hedefi (MW), zaman adımı, verim ve kullanılabilir şarj aralığı | Ece ve Mehmet Burak | Güç açığından batarya gücünü (MW), açığın süresinden kullanılabilir kapasiteyi (MWh) belirlemek. |
| Türbin, temel, kurulum, kablo ve işletme maliyetleri (EUR, EUR/yıl), fiyat yılı, iskonto oranı (%) ve ömür (yıl) | Onur | Yıllıklaştırılmış maliyeti net yıllık üretime bölerek LCOE’yi (EUR/MWh) belirlemek. |
| Türbin konumu ve nokta derinliği (m), nominal rotor itkisi (MN), kesit modülü (m³) | Kıvanç ve Bora Aybars | Temeli değerlendirmek, momenti (MN·m) ve uygun kesit bilgisiyle nominal eğilme gerilmesini (MPa) hesaplamak. |
| Deneme yerleşimi, kablo koridoru, güncel deniz ve koruma sınırları, rıhtım ve vinç verileri, şebeke bağlantı kapasitesi | Onur, Kıvanç, Bora Aybars ve ekip | Yerleşimin, nakliye ve kurulumun, bağlantı seçeneğinin uygulanabilirliğini değerlendirmek. |

## Tutarsızlıklar ve doğrulama sınırı

- `Feng497.txt` üç farklı aday bölge öngörüyor. Revize saha raporu dört İzmir hücresini karşılaştırıyor. Betz karşılaştırması metin planında Ece’ye, PDF çalışma planında Bora Aybars’a atanmış.
- Revize saha raporu 57,3 m hücre ortalamasıyla geçici jacket seçeneğini, türbin belgeleri 76 m istasyon derinliğiyle yüzer seçeneği tartışıyor. Nihai türbin noktasında derinlik ve temel tipi teyit bekliyor.
- Türbin PDF’si azami rotor hızını 7,55 rpm, Excel 7,56 rpm olarak veriyor. Türbin belgeleri ayrıca 15 MW, 0,792 rad/s ve 21,03 MN·m jeneratör değerlerinin aynı çalışma noktasıyla uyuşmadığını kaydediyor.
- Excel’de `Engineering Calculations!C17` ve `Calculations!B7` nasel toplamı yerine rulman hücresine, `Handling & Installation!C10` yüzer kule kütlesi yerine nominal güç hücresine bağlı. Formüller düzeltilmedi veya yeniden hesaplanmadı.
- Ece’nin atıf yaptığı `Aliaga_Site_Wind_Resource.pdf` ve ham ölçüm serisi kaynak klasöründe bulunmadı. Dış kaynaklar bağımsız doğrulanmadı.
