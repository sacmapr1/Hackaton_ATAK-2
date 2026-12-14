# Veri Kaynakları Listesi

Teslim paketinin zorunlu parçası. Şartname md. 8.2-d: *"Sunumdaki tüm sayısal
iddiaların kaynağı Veri Kaynakları Listesinde gösterilir."*

İndirme tarihi (hepsi): **2026-12-14**
Yeniden üretmek için: `python tools/01_download.py`

---

## 1. Projenin çekirdek verisi

### 1.1 NASA POWER — saatlik güneş ışınımı
| | |
|---|---|
| Sağlayıcı | NASA Langley Research Center (POWER Project) |
| Bağlantı | https://power.larc.nasa.gov/api/temporal/hourly/point |
| Lisans | Kamuya açık (ABD Hükümeti eseri, telif yok) — **API anahtarı gerekmez** |
| Kapsam | 81 il merkezi × 2023 × 8.760 saat |
| Parametreler | `ALLSKY_SFC_SW_DWN` (GHI), `ALLSKY_SFC_SW_DNI` (DNI), `ALLSKY_SFC_SW_DIFF` (DHI), `T2M` |
| Ne için | Eğim/azimut/tracker hesabının **fiziksel girdisi**; tüm kWh sonuçları bundan çıkar |
| Uyarı | Saatlik veri `LST` (= UTC+2, saat başı etiketli) — `-1.5 saat` ile UTC'ye çevrildi, iki bağımsız yöntemle doğrulandı. Arazi gölgelenmesi modelde **yok**. |

### 1.2 PVGIS — referans optimum eğim ve verim
| | |
|---|---|
| Sağlayıcı | Avrupa Komisyonu Ortak Araştırma Merkezi (JRC) |
| Bağlantı | https://re.jrc.ec.europa.eu/api/v5_2/PVcalc |
| Lisans | Ücretsiz, ticari olmayan ve ticari kullanıma açık (JRC) — **API anahtarı gerekmez** |
| Veri tabanı | **PVGIS-SARAH2** (uydu), sınırlar 2005–2020; ERA5 meteoroloji |
| Kapsam | 81 il |
| Ne için | (a) haritadaki "en iyi eğim" değerleri, (b) **modelimizin bağımsız doğrulaması** |
| Uyarı | DEM tabanlı ufuk gölgelenmesi içerir → dağlık/karadeniz illerinde bizim modelden ayrışır (beklenen). |

### 1.3 GeoNames — il koordinatları
| | |
|---|---|
| Sağlayıcı | GeoNames |
| Bağlantı | https://download.geonames.org/export/dump/TR.zip |
| Lisans | CC BY 4.0 |
| Ne için | 81 ilin enlem/boylamı (`ADM1` = il merkezi kayıtları) |

---

## 2. Şartnamede önerilen Kaggle setleri (kullanıldı)

### 2.1 Hourly energy data, Türkiye 2018-2023 ★ birincil
| | |
|---|---|
| Bağlantı | https://www.kaggle.com/datasets/ahmetzamanis/energy-consumption-and-pricing-trkiye-2018-2023 |
| Lisans | **CC BY-SA 4.0** |
| Boyut | 8,3 MB · 52.584 satır · 2018–2023 saatlik |
| Kolonlar | `consumption_MWh`, `total_generation_MWh`, kaynak bazlı üretim (`solar`, `wind`, `natural_gas`…), `TRY/MWh`, `USD/MWh` |
| Ne için | (a) gerçek saatlik güneş üretim profili (çan eğrisi grafiği), (b) **gerçek TL/MWh fiyat serisi** → geri ödeme hesabı, (c) kendi modelimizin ürettiği eğrinin gerçekle karşılaştırılması |
| ⚠️ Kritik uyarı | `solar` kolonu Türkiye'nin **tam** güneş üretimi değil. 2022: 2,8 TWh; resmî toplam ~15 TWh. **Oran/pay yüzdesi olarak kullanılmaz**, sadece profil şekli ve trend için. Fiyat kolonu ise gerçekçi (2022 ort. 2.511 TL/MWh ≈ resmî PTF). |

### 2.2 Electrical Power Demand In Turkey (EPİAŞ) — yedek
| | |
|---|---|
| Bağlantı | https://www.kaggle.com/datasets/dharanikra/electrical-power-demand-in-turkey |
| Lisans | **"Unknown"** ⚠️ |
| Ne için | 2.1 ile aynı veri (birebir aynı `Solar` değerleri). **Lisansı belirsiz olduğu için birincil kaynak yapılmadı** — jüri sorusuna karşı yedek olarak tutuldu. |

### 2.3 Hourly Power Consumption of Turkey (2016-2020) — yedek
| | |
|---|---|
| Bağlantı | https://www.kaggle.com/datasets/hgultekin/hourly-power-consumption-of-turkey-20162020 |
| Lisans | Database: Open Database, Contents: Database Contents |
| Ne için | EXIST resmî saatlik tüketim; yalnızca talebin yıllık büyümesi bağlamı için |

### 2.4 Weather in Istanbul
| | |
|---|---|
| Bağlantı | https://www.kaggle.com/datasets/rukenmissonnier/weather-in-istanbul |
| Lisans | Other (açıklamada belirtilmiş) |
| Ne için | Günlük `solarradiation` (W/m²), `solarenergy`, `cloudcover`, sıcaklık → bulutluluk ve **panel sıcaklık kaybı (derating)** |

### 2.5 Marmara Air Quality Data 2024 – Istanbul Kandilli
| | |
|---|---|
| Bağlantı | https://www.kaggle.com/datasets/pinuto/marmara-air-quality-data-2024-istanbul-kandilli |
| Lisans | **MIT** |
| Boyut | 6,8 KB |
| Ne için | PM10 / toz → panel **tozlanma (soiling)** kaybı için destekleyici gösterge |

### 2.6 Solar Radiation and Meteorological Dataset
| | |
|---|---|
| Bağlantı | https://www.kaggle.com/datasets/ibrahimkiziloklu/solar-radiation-dataset |
| Lisans | **CC0 1.0 (kamu malı)** |
| Boyut | 6,2 MB · saatlik · 2017–2019 |
| Kolonlar | GHI, DNI, DHI, Clearsky GHI/DNI/DHI, Solar Zenith Angle, Temperature, Pressure |
| Ne için | Bağımsız üçüncü ışınım kaynağı; zenith açısı kolonu **güneş geometrisi kodumuzu test etmek** için ideal |
| ⚠️ Uyarı | Veri seti açıklamasında konum net değil — **konum doğrulanmadan** "Türkiye verisi" denmemeli |

---

## 3. Kullanılmayan şartname setleri (ve nedeni)

| Set | Neden kullanılmadı |
|---|---|
| Garbage Classification / Garbage Dataset / Waste Classification / CNN: Waste | TA-2 (Sıfır Atık) konusu; enerji yerleşimi sorusuyla ilgisiz |
| Crop statistics FAO / Crop Yield Prediction / Global Food Security Index | TA-4 (Gıda Güvenliği); ilgisiz |
| UrbanAirNet | Konum/istasyon bazlı ama güneş ışınımı yok; yalnızca tozlanma için dolaylı |
| Urban Heat Island (UHI) Monitoring | Yalnızca TA-3'e geçilirse anlamlı; MCP de "gerçek mi sentetik mi doğrulanmalı" diye işaretliyor |
| GovDataHub/climate-energy-open-datasets | Veri değil **katalog**; yalnızca kaynak bulmak için |

---

## 4. Doğrulama sonucu (jüriye gösterilecek)

Modelimiz, hiç görmediği PVGIS-SARAH2 uydu verisine karşı test edildi:

| Ölçüt | Sonuç |
|---|---|
| İl sayısı | 81 |
| Optimum eğim sapması | ortalama **1,46°** |
| ±2° içinde | **69 / 81 il** |
| Yıllık ışınım (POA) sapması | ortalama %5,3 · medyan **%4,3** |
| ±%5 içinde | 49 / 81 il |

Sapmanın büyük olduğu iller (Trabzon, Rize, Artvin) **dağlık/deniz kenarı** ve
PVGIS'in DEM ufuk gölgelenmesini kullanıyor olmasıyla açıklanıyor; bizim modelde
ufuk gölgelenmesi yok. Bu bir hata değil, **bilinen ve beyan edilen** bir sınırdır.

---

## 5. Varsayımlar (veri değil — sunumda "varsayım" olarak etiketlenmeli)

| Parametre | Değer | Not |
|---|---|---|
| Sistem performans oranı (PR) | 0,80 | Kablo + inverter + sıcaklık + tozlanma |
| Panel Ufku albedo | 0,20 | Çimen/beton ortalama |
| Şebeke emisyon faktörü | ~0,44 kgCO₂e/kWh | **Doğrulanmalı** (Ember / TEİAŞ) — sunumda kaynak göster |
| Perakende elektrik fiyatı | kullanıcı girer | Veri setindeki TL/MWh **PTF (toptan)**; ev abonesinin ödediği değil |
