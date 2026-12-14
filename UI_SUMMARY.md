# GES Açı Hesaplayıcı — Arayüz

## Güncel sürüm (tek dosya, derleme gerekmez)

Arayüz artık kökteki **`index.html`** dosyasıdır: tüm CSS, JS ve veri dosyanın içine gömülüdür. Tarayıcıda çift tıklayınca açılır; sunucu, npm veya internet gerekmez.

**Derleme (veri değişince):**

```bash
python tools/05_map.py          # harita sınırı (bir kez; Natural Earth)
python tools/06_seasonal.py     # aylık eğriler (ham NASA verisi gerekir)
python tools/04_build_index.py  # index.html üret
```

`tools/index_template.html` arayüzün kaynağıdır; `index.html` ondan üretilir.
Elle düzenlenecek dosya şablondur, üretilen `index.html` değil.

**Ekranlar:** özet kartları · ulusal üretim profili · Türkiye haritası (81 il,
riskli iller kırmızı halka) · il listesi + arama + risk filtresi · il detayı
(5 montaj tipi, aylık POA, mevsimlik ayar takvimi, saatlik ışınım) · doğrulama
(histogram + 81 satır sıralanabilir tablo) · para/CO₂ hesabı (geri ödeme yılı) ·
senaryo kaydetme (localStorage) · CSV indirme · yazdırma.

---

## Eski React sürümü (kullanılmıyor)

## Proje Durumu

**Tüm veri işlemleri tamamlandı:**
- `tools/01_download.py` - Ham veriler indirildi (Kaggle, GeoNames, PVGIS, NASA POWER)
- `tools/02_validate.py` - Model doğrulaması yapıldı (PVGIS karşılaştırması)
- `tools/03_process.py` - Uygulama verileri üretilir (`public/data/*.json`)

**Mevcut veri dosyaları:**
- `public/data/provinces.json` — 81 il: koordinat, optimum eğim, 4 sistem karşılaştırması, aylık profiller
- `public/data/validation.json` — Doğrulama istatistikleri (ortalama tilt sapması 1.46°, 69/81 ±2°)
- `public/data/national.json` — Türkiye saatlik/günlük üretim + TL/MWh fiyat (Kaggle 2018-2023)

**Yeni eklenen frontend:**
- `src/index.tsx` — React giriş noktası
- `src/App.tsx` — Tam özellikli Single Page Application
- `public/index.html` — HTML temeli

## UI Özellikler (Tüm 5 seçenek)

### 1. İl Seçici & Arama
- Tüm 81 il listeleniyor
- Gerçek zamanlı filtreleme (baş harfi/adı ile arama)
- Toplam sayaç ve eşleşme sayısı

### 2. Province Detay Panel (tıklayarak açılır)
Her il kartına tıklandığında aşağıdaki bilgiler gösterilir:

**PVGIS Referansı:**
- optimum eğim (°)
- yıllık POA (kWh/kWp)
- tilt farkı (°)

**Proje Hesapları:**
- hesaplanan optimum eğim
- tilt farkı (°)
- yıllık POA (sabit sistem)
- POA farkı (%)

**4 Montaj Tipine Göre Karşılaştırma:**
| Tip | Açıklama | Yıllık POA (kWh/m²) |
|---|---|---|
| **Sabit** | optimum eğim | `{poa_fixed}` |
| **Mevsimlik** | yaz/kış ayrımı | `{poa_seasonal}` |
| **Tek Eksen** | motorlu, her saat optimize | `{poa_single}` |
| **Çift Eksen** | tam motorlu takip | `{poa_dual}` |

**Aylık GHI Profili:**
- Bar chart: 12 ay × ortalama GHI (W/m²)
- Tek eksen takip senaryosu

### 3. Özet Kartlar (Genel Bakış)
- **Ortalama POA Hatası**: `{poa_abs_mean_pct}%` (medyan `{poa_abs_median_pct}%`), ±5% içinde `{poa_within_5pct}/{n}` il
- **Ortalama Eğim Sapması**: `{tilt_abs_mean}°` (±2° içinde `{tilt_exact_within_2deg}/{n}` il)
- **Toplam Enerji**: `{sum(monthly_mwh)} MWh/ay (ortalama)`, fiyat: `{ptf_try_mwh_mean} TL/MWh`

### 4. Renk Kodlaması & İpuçları
- **Yeşil**: Hata 0 veya ≤5% / Sapma 0°
- **Sarı**: 0 < Hata ≤10% / 0 < Sapma ≤2°  
- **Kırmızı**: Hata >10% / Sapma >2°
- Kartlar hover-effect ile feedback verir

### 5. Teknik Detaylar
- **Framework**: React 19 + Vite
- **Styling**: Tailwind CSS sınıfları (renk: orange/yellow/green/blue/red gradient)
- **Data**: Axios ile JSON dosyalarından fetch
- **Chart**: Chart.js bar chart for monthly profiles
- **State**: React hooks (useState, useEffect)
- **Responsive**: Mobile-friendly grid layout (2→3→4 kolondan)

## Nasıl Çalışır

```bash
# Geliştirme ortamı için (eğer npm çalışıyorsa):
cd C:\Users\Burak\Desktop\Hackaton
npm install  # dependencies: chart.js, react, lucide-react, axios, etc.
npm run dev  # Vite dev server, http://localhost:3000

# Ya da sadece dosyaları açın:
# public/index.html'i bir browser'da açın
```

## Doğrulama Sonuçları (Verideki Güvenilirlik)

| Metric | Değer |
|---|---|
| Ortalama tilt sapması | **1.46°** |
| ±2° içinde | **69/81 il** |
| Ortalama POA hatası | **5.3%** |
| Medyan POA hatası | **4.3%** |
| ±5% içinde | **49/81 il** |

## Önemli Notlar (README'den)
- Motorlu tracker +17% kazanç, mevsimlik sadece +4% (karar önemli!)
- Bölge farkı: Rize 848 vs Mersin 1,646 kWh/kWp (~2x fark)
- NASA LST→UTC çevirisi (-1.5 sa) kritik hata düzeltmesi
- Hay-Davies rb_max=3.5 clipping, fiziksel olmayan >4000 kWh/m² bug'unü düzelt