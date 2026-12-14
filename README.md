# ATAKSAN — Otonom Güneş & Batarya Optimizasyon Platformu

**Ahmet Keleşoğlu Fen Lisesi · İklim Verisinden Akıllı Çözümlere**

> Bu proje tek bir HTML dosyasıdır. Çevrimdışı çalışır. İnternet gerekmez.

---

## 1. Dosyalar

| Dosya / Klasör | Ne |
|---|---|
| `index.html` | Uygulamanın tamamı (HTML + CSS + JS). Aç ve çalıştır. |
| `prompt-book/` | Prompt kayıtları. `Burak.md` içinde K-01 – K-08 kayıtları var. |
| `.git` | Git geçmişi. |

Eski `src/`, `tools/`, `data/`, `public/` gibi dosyalar silindi. Uygulama kodunun tamamı `index.html` içindedir.

---

## 2. Nasıl açılır?

- `index.html` dosyasına çift tıkla. Tarayıcı `file://` ile açar.
- Sunucu, npm veya kurulum gerekmez.
- Harita çevrimdışı canvas haritadır. Döşeme indirmez. Leaflet yoktur.
- Sayfada çalışan tek ağ çağrısı yoktur. Kod içinde yalnızca bir Kaggle referansı yorum olarak vardır. Sayfa altta "Veri Kaynakları" bölümünü gösterir.

---

## 3. Arayüzde ne var?

Sol panelde saha, hava modeli ve ekonomi girdileri vardır. Sağ panelde sonuçlar vardır.

| Bölüm | Ne yapar |
|---|---|
| Harita ve 4–5 nokta poligonu | Noktaya tıklayarak saha seçersin. Alan ve merkez çıkar. Google Earth KML/GeoJSON da yükleyebilirsin. |
| Hero öneri | En uygun kurulumu gösterir: montaj tipi, eğim, hücre ve batarya metrikleri. |
| Boyutlandırma | Hücre, panel, batarya, şarj ve hat boyutu çıkar. Seçim nedeni listelenir. |
| "Bunun yerine şunu seçseydim ne olurdu?" | Alternatifleri ana öneriyle yan yana karşılaştırır. |
| Kurulum karşılaştırması | Sabit, tek eksen ve çift eksen kurulumlarda özgül verim ve LCOE karşılaştırılır. |
| Eğim ve zamanlama | Eğim taraması ve izleme/backtracking grafiği gösterir. |
| Günlük üretim & batarya profili | Yıl içinden bir gün seçersin. Üretim ve batarya eğrisini gösterir. |
| Güneş yolu | Seçili gün için güneş yüksekliği ve azimutu gösterir. |
| Saha kesiti ve gölge | Arazi eğimi ve saate göre gölge sanatını gösterir. |
| Yıllık/dakikalık özet | Yıllık üretim ve pik değerler çıkar. |
| Sekiz mini zekâ modülü | Kural tabanlı skorlar: güneş, bulut, yapılı çevre, gölge, sıcaklık, batarya, tarife ve talep. Skorlar simülasyon çıktısına bağlıdır. "Yapay zekâ" değildir. |
| 2035 projeksiyonu | Üretim ve kâr/zarar projeksiyonu. Model §5 içindedir. |
| Yerel teknik danışman | Soruna dosyanın kendi hesaplarından yanıt verir. Dış API kullanmaz. |
| Veri Kaynakları | Tüm sayısal iddiaların kaynağı. |

---

## 4. Veri kaynakları

Sayfada her görselin altında kaynak notu yazar. Özet:

| Veri | Kaynak |
|---|---|
| Saatlik GHI/DNI/DHI/T2M, 81 il × 2023 | **NASA POWER** (ABD Hükümeti eseri). LST→UTC (−1,5 sa) düzeltmesi ile. |
| Optimum eğim ve verim referansı, 81 il | **PVGIS-SARAH2 (AB JRC)**. Yalnızca bağımsız doğrulama için. |
| İl koordinatları | **GeoNames (CC BY 4.0)**, ADM1. |
| PTF fiyat serisi ve saatlik profil şekli, 2018–2023 | **Kaggle — Hourly energy data, Türkiye 2018–2023 (EPİAŞ/EXIST, CC BY-SA 4.0)**. Tarife eğiliminin tek kaynağıdır. `solar` kolonu toplam üretim değildir. Pay yüzdesi çıkarılmaz. |
| Bulut ve sıcaklık bağlamı, 2000 gün | **Kaggle — Weather in Istanbul**. Panel sıcaklık kaybı (derating) için. |
| PM10 toz bağlamı | **Kaggle — Marmara Air Quality 2024 Kandilli (MIT)**. Ortalama 29,1 µg/m³. |
| Üçüncü ışınım kaynağı, 2017–2019 | **Kaggle — Solar Radiation and Meteorological Dataset (CC0)**. Konumu doğrulanmadı. "Türkiye verisi" denmez. |

Doğrulama sonucu (81 il, PVGIS-SARAH2): optimum eğim sapması ort. **1,46°**, 69/81 il ±2° içinde. Yıllık POA hatası ort. **%5,3**, medyan **%4,3**. Özgül verim aralığı **848 (Rize) – 1.646 (Mersin) kWh/kWp**.

---

## 5. 2035 projeksiyon modeli

- **Üretim:** `simülasyon çıktısı × (1 − %0,5)^yıl`. Panel bozunması varsayımıdır.
- **İklim eğilimi:** **%0**. Gerçek iklim eğimi verisi yoktur. Değer uydurulmadı.
- **Tarife:** Kaggle PTF serisi (2018–2023: 232, 260, 279, 508, 2.511, 2.189 TL/MWh) üzerine log-lineer eğilim. Ham büyüme **+%70/yıl** çıkar. Ham değer geleceğe taşınamaz diye **+%30/yıl** sınırı uygulandı. Sınır sayfada yazılır.
- **Diğer:** Vergi %25, OPEX +%15/yıl, batarya yenileme 2033. Bunlar varsayımdır.

PTF toptan fiyattır. Ev abonesinin ödediği fiyat değildir.

---

## 6. Varsayımlar ve sınırlar

- Sistem performans oranı (PR): **0,80**. Toprak albedo: **0,20**.
- Hava modeli sentetik sunulur. Enlem ve eğime ayarlanır. Ölçüm değildir. Gerçek ölçüm CSV yükleyebilirsin.
- Arazi/ufuk gölgelenmesi yoktur. Saha kesitindeki engel yüksekliği poligon şeklinden türetilir. Yaklaşıktır.
- NASA ~0,5° çözünürlük kullanır. Mikro ölçek (çatı, baca gölgesi) yoktur.
- CAPEX, tarife ve günlük yük kullanıcı girdisidir.
- Ekonomi hesabı nominal TL ile çalışır. Gelirler tüm üretim aynı tarifeden satılır.

---

## 7. Prompt Book

Şartname en az 5 önemli prompt ister. Bu klasörde kayıtlar `prompt-book/Burak.md` içindedir: K-01 – K-08 (8 kayıt). Her kayıtta araç, amaç, prompt metni, çıktı özeti ve doğrulama vardır. Doğrulama "kontrol ettim" değildir. Kontrol yöntemi ve sonucu yazar.

---
