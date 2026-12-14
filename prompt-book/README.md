# Prompt Book · [TAKIM ADI]

**Etkinlik:** İklim Verisinden Akıllı Çözümlere Öğrenci Hackathonu · 14 Aralık 2026
**Okul:** [OKUL ADI] · **Tematik alan:** [TA-1 / TA-2 / TA-3 / TA-4] · **Görev Kartı:** [AD]
**Teslim:** 16.00 · **Bu dosya:** giriş sayfası (jüri buradan başlar)

---

## 1. Bu klasör nedir?

Şartname, Prompt Book'ta **en az 5 önemli prompt** istiyor. Her kayıtta şu beş bilgi zorunlu:
**araç · amaç · prompt metni · çıktı özeti · doğrulama**.

Bizde 3 kişi var, kişi başı **2 kayıt** yazıyoruz → toplam **6 kayıt** (asgari 5'in üstünde).

| Dosya | Kim | Kayıtlar |
|---|---|---|
| [`kisi-1.md`](kisi-1.md) | [Ad Soyad 1] | K-01, K-02 |
| [`kisi-2.md`](kisi-2.md) | [Ad Soyad 2] | K-03, K-04 |
| [`kisi-3.md`](kisi-3.md) | [Ad Soyad 3] | K-05, K-06 |
| [`_sablon.md`](_sablon.md) | — | Boş kayıt kalıbı + doldurulmuş örnek |

> Herkes her işten sorumlu; kayıtlar sadece **kimin yazdığını** gösterir, iş bölümünü değil.

---

## 2. Kayıt dizini (doldurulacak)

| No | Başlık | Faz | Araç | Durum |
|---|---|---|---|---|
| K-01 | [başlık] | Faz 1 | [araç] | [✅/✏️/❌] |
| K-02 | [başlık] | Faz 1–2 | [araç] | [✅/✏️/❌] |
| K-03 | [başlık] | Faz 2a | [araç] | [✅/✏️/❌] |
| K-04 | [başlık] | Faz 2b | [araç] | [✅/✏️/❌] |
| K-05 | [başlık] | Faz 2b | [araç] | [✅/✏️/❌] |
| K-06 | [başlık] | Faz 3 | [araç] | [✅/✏️/❌] |

**Durum işaretleri:** ✅ kabul edildi · ✏️ düzeltilerek kullanıldı · ❌ reddedildi

---

## 3. Zaman planı (300 dk yarışma süresi)

| Faz | Saat | Kaç kayıt | Ne tür prompt |
|---|---|---|---|
| Faz 1 · problem + veri keşfi | 10.00–11.00 | 2 | problem cümlesi netleştirme, veri seti seçimi/keşfi |
| Faz 2a · analiz | 11.00–12.30 | 2 | temizleme, grafik üretimi, kod hatası çözme |
| Faz 2b · prototip | 13.30–15.00 | 1–2 | arayüz/kod iskeleti, test senaryosu |
| Faz 3 · ürünleştirme | 15.00–16.00 | 1 | README, sunum metni, 3 dk anlatı |

Kural: **promptu yazdığın an kaydet**, sonra hatırlamaya çalışma. 16.00'da yazmaya başlarsan yetişmez.

---

## 4. Jüri 30 saniyede neye bakıyor?

- [ ] En az 5 kayıt var (bizde 6)
- [ ] Her kayıtta 5 alan dolu: araç, amaç, prompt metni, çıktı özeti, doğrulama
- [ ] Prompt metinleri **kopyalanabilir** halde (kod bloğu içinde)
- [ ] Doğrulama bölümü boş değil — "kontrol ettim" değil, **nasıl** kontrol edildiği yazılı
- [ ] En az bir kayıtta çıktının **reddedildiği veya düzeltildiği** görülüyor (bu, sorumlu kullanımın kanıtı)
- [ ] Kayıtlar **YZ Kullanım Beyanı** ile tutarlı (aynı araçlar, aynı aşamalar)
- [ ] Kişisel veri, TC kimlik no, telefon, adres, parola, API anahtarı **yok**

---

## 5. Uyulması zorunlu kurallar (şartnameden)

1. **Beyan zorunlu:** Kullandığın her araç ve aşama YZ Kullanım Beyanı'nda yer almalı. Beyan edilmeyen kullanım akademik dürüstlük ihlali sayılır.
2. **Kişisel veri yasak:** Promptlara ad-soyad, TC kimlik no, telefon, adres, fotoğraf, ses veya sağlık bilgisi yazma. Gerekirse **kurgusal veri** kullan ve "kurgusal" diye belirt.
3. **Veri dürüstlüğü:** YZ'nin ürettiği tahmini/sentetik veri gerçek ölçüm gibi sunulamaz. Grafiklerde "örnek/sentetik veri" etiketi kullan.
4. **Önceden hazırlık yasak:** Açılıştan önce yazılmış kod/tasarım/sunum kullanılamaz. Bu şablon bir **kayıt defteridir**, hazır içerik değildir.
5. **Dış yardım yasak:** Danışman öğretmen, veli veya başka takım adınıza kod/tasarım/sunum üretemez.
6. **Görsel üretimi:** Gerçek kişilerin (özellikle 18 yaş altının) yüz/ses benzerliği kullanılamaz; telifli marka taklit edilemez.

---

## 6. Doğrulama nasıl yazılır? (en çok puan kaybettiren yer)

Kötü: "Çıktıyı kontrol ettim, doğruydu."
İyi: "Üretilen 8 satırlık kod `node dosya.js` ile çalıştırıldı; toplam satır sayısı CSV'deki 1.240 kayıtla eşleşti. İki sütun adı yanlıştı, elle düzeltildi."

Şu üç soruyu cevapla:
1. **Neyle** kontrol ettim? (kaynak belge, ikinci araç, çalıştırma, elle hesap)
2. **Ne buldum?** (doğru / eksik / yanlış)
3. **Ne yaptım?** (olduğu gibi kullandım / düzelttim / reddettim ve neden)
