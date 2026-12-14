# GES Açı Hesaplayıcı — veri katmanı

> **İklim Verisinden Akıllı Çözümlere** öğrenci hackathonu (14.12.2026) ·
> TA-1 Temiz Enerji Dönüşümü / TA-3 İklime Dirençli Şehirler

Bir güneş panelinin **nasıl yönlendirileceğini** (azimut), **hangi açıyla
eğileceğini** (eğim) ve **motorlu takip sisteminin parasını hak edip
etmediğini** hesaplayan bir karar aracının **doğrulanmış veri katmanı**.

## Neden bu katman hazır, prototip değil?

Şartname md. 8.2-c: açılıştan önce yazılmış **kod/tasarım/sunum** kullanılamaz,
ancak **açık veri setleri ve bunların hazır CSV hâline getirilmesi** bu yasağın
dışında (organizatörler de veriyi önceden hazırlayıp veriyor).
Bu depo tam olarak o istisnanın içinde: **ham veri + işlenmiş veri**.
Ekrandaki prototip etkinlik günü yazılmalı.

## Ne var?

```
data/raw/            ham indirmeler (git'e girmiyor, ~60 MB)
  kaggle/            şartnamede geçen Kaggle setleri
  pvgis/             81 il optimum eğim (PVGIS-SARAH2)
  nasa/              81 il saatlik GHI/DNI/DHI (2023)
  geo/               81 il koordinatı (GeoNames, CC BY 4.0)

public/data/         uygulamanın okuyacağı hazır JSON (~450 KB)
  provinces.json     81 il: koordinat, optimum eğim, 4 sistem sonucu, aylık seri
  national.json      gerçek saatlik güneş üretim profili + gerçek TL/MWh fiyat
  validation.json    modelin PVGIS'e karşı başarısı (81 il, il bazında)

tools/               veri hattı (etkinlik öncesi çalıştırılır)
  01_download.py     ham veriyi indir (Kaggle + GeoNames + PVGIS + NASA)
  02_validate.py     modeli PVGIS'e karşı test et
  03_process.py      public/data/*.json üret
  solar.py           güneş geometrisi + düzlem ışınımı modeli
  datasets.py        okuyucular (NASA zaman düzeltmesi burada)

DATA_SOURCES.md      teslim edilecek Veri Kaynakları Listesi
```

## Sıfırdan üretmek

```bash
pip install pandas numpy requests
python tools/01_download.py     # ~5 dk (PVGIS/NASA'ya saygılı beklemelerle)
python tools/02_validate.py     # model doğrulama raporu
python tools/03_process.py      # public/data/*.json
```

## Model ne yapıyor?

1. **Güneş konumu** — NOAA algoritması ile enlem/boylam/gün/saatten zenit ve azimut.
2. **Düzlem ışınımı (POA)** — Hay-Davies anizotropik gökyüzü modeli:
   direkt + difüz + zemin yansıması.
3. **Dört montaj tipi** — sabit, mevsimlik 2 konum, tek eksen (K-G yatay),
   çift eksen. Tek eksenli tracker'da dönme açısı her saat için sayısal olarak
   maksimize edilir.
4. **Enerji** — `kWh = POA × PR` (PR = 0,80 varsayım).

## Doğrulama (asıl satılacak kısım)

Kendi modelimizi hiç kullanmadığımız bir kaynakla — PVGIS-SARAH2 uydusu — 81 il
için karşılaştırdık:

| Ölçüt | Sonuç |
|---|---|
| Optimum eğim sapması | ortalama **1,46°** |
| ±2° içinde | **69 / 81 il** |
| Yıllık ışınım sapması | medyan **%4,3** |

Yani hesap "biz uydurduk" değil; bağımsız uydu verisiyle sınanmış.

> Bu kıyaslamada yakalanan iki gerçek hata da kayıtlı: (1) NASA saatlik verisi
> `LST` etiketli, UTC değil — düzeltilmeden model 20°+ sapan eğim veriyordu;
> (2) Hay-Davies difüz teriminde anizotropi indeksi yanlış kullanılınca
> tracker verimi fiziksel olmayan 4.000 kWh/m² çıkıyordu. İkisi de düzeltildi.
> **Prompt Book'a "veriyi nasıl doğruladık" örneği olarak yazılabilir.**

## Sonuçlar — fikrin gerçek cevabı

81 il üzerinden ortalama:

| Montaj tipi | Sabit eğime göre kazanç | Yorum |
|---|---|---|
| Sabit (optimum eğim) | — | Türkiye'de optimum **30–34°**, ortalama 32,3° |
| Mevsimlik 2 konum (elle) | **+%4,0** | Bedava ama kazanç küçük |
| Tek eksen (motorlu) | **+%17,0** | 13,5–21,3% aralığı |
| Çift eksen (motorlu) | **+%22,5** | 17,1–25,9% aralığı |

⚠️ **Dikkat — başlangıçtaki tahminimiz yanlıştı.** "Mevsimlik elle ayar, motorlu
tracker kazancının çoğunu yakalar" diye düşünmüştük; veri bunu **çürüttü**:
mevsimlik ayar yalnızca +%4 verirken tek eksenli tracker +%17 veriyor.
Yani motor kararı gerçekten bir **para kararı**; "boşuna motor almayın" demek
veriyle savunulamaz. Doğru çerçeve şu:

> Motorlu tracker **kışın** ve **yüksek DNI'li iç bölgelerde** kazandırır;
> ama maliyeti ~1,5–2× ve bakım gerektirir. Karar, kWh kazancının TL'ye
> çevrilip sistem maliyetiyle kıyaslanmasıyla verilir — bu hesap arayüzün işi.

Ayrıca yıllık verim **848 kWh/kWp (Rize)** ile **1.646 kWh/kWp (Mersin)**
arasında — neredeyse **2 kat** fark. Yer seçimi, açıdan daha önemli.

## Bilinen sınırlar (sunumda söylenmeli)

- Arazi/ufuk gölgelenmesi yok (PVGIS'te var) → dağlık illerde sapma.
- NASA POWER ~0,5° çözünürlüklü uydu ürünü; mikro-ölçek (çatı, baca gölgesi) yok.
- Ekonomi hesabı varsayımlara dayanıyor: PR, panel+inverter+motor maliyeti,
  perakende fiyat. Hepsi arayüzde **değiştirilebilir** olmalı.
