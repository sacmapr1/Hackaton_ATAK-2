# Kayıt Şablonu ve Doldurulmuş Örnek

Bu dosya teslim edilmez, referans içindir. `kisi-1.md` … `kisi-3.md` dosyalarındaki kayıtları
bu kalıba göre doldur.

---

## A. Boş kayıt kalıbı (kopyala → kişi dosyana yapıştır)

```markdown
### K-XX · [Kısa başlık — 6 kelimeyi geçmesin]

| Alan | Değer |
|---|---|
| Kayıt no | K-XX |
| Kişi | [Ad] |
| Faz / saat | Faz [1/2a/2b/3] · [ss.dd] |
| Araç ve model | [örn. OpenCode · ücretsiz model adı / ChatGPT / Gemini] |
| Amaç | [bu promptla ne elde etmek istedin — tek cümle] |
| Durum | ✅ / ✏️ / ❌ |
| Kanıt | [dosya adı, satır no, ekran görüntüsü adı] |

**Prompt**

```
[promptun tam metni, olduğu gibi]
```

**Çıktı özeti**

[2–4 cümle: araç ne verdi, hangi kısmı işe yaradı]

**Doğrulama**

- **Nasıl kontrol ettim:** [kaynak / çalıştırma / ikinci araç / elle hesap]
- **Sonuç:** [doğru · eksik · yanlış — hangi kısmı]
- **Ne yaptım:** [kullandım / düzelttim / reddettim] — [neden]
```

---

## B. Doldurulmuş örnek (K-00)

> Aşağıdaki örnek **kurgusaldır**, sadece biçimi göstermek için. Kendi kayıtlarında gerçek araç ve
> gerçek çıktıları yaz.

### K-00 · Veri setindeki eksik değerleri bulma

| Alan | Değer |
|---|---|
| Kayıt no | K-00 |
| Kişi | Örnek Kişi |
| Faz / saat | Faz 2a · 11.15 |
| Araç ve model | OpenCode · ücretsiz dil modeli |
| Amaç | Seçtiğimiz CSV'de hangi sütunlarda eksik/bozuk veri olduğunu hızlıca görmek |
| Durum | ✏️ |
| Kanıt | `veri-on-kontrol.py`, terminal çıktısı `ekran-01.png` |

**Prompt**

```
Elimde bir iklim verisi CSV'si var. Sütunlar: tarih, sehir, sicaklik_c, yagis_mm, enerji_kwh.

Görev: Bu veriyi temizlemek için bir Python betiği yaz.
Kurallar:
- pandas kullan, başka kütüphane kullanma.
- Eksik değer sayısını her sütun için yazdır.
- Sayısal sütunlarda negatif veya 999'dan büyük değer varsa "şüpheli" olarak işaretle, silme.
- Hiçbir satırı veriye ekleme, sadece raporla.
- Kodu yorum satırlarıyla açıkla, lise seviyesinde sade olsun.

Çıktı: tek dosya, çalıştırılabilir kod + kısa açıklama.
```

**Çıktı özeti**

pandas ile 30 satırlık bir betik üretti: sütun bazlı `isna().sum()` raporu ve 999 kontrolü vardı.
Betik çalıştı ve 1.240 satırın 87'sinde `yagis_mm` boş olduğunu gösterdi. Ayrıca `tarih` sütununu
metin olarak bıraktığı için gruplama yapılamıyordu.

**Doğrulama**

- **Nasıl kontrol ettim:** Betiği `python veri-on-kontrol.py` ile çalıştırdım; toplam satır sayısını CSV'yi Excel'de açıp elle saydığım 1.240 ile karşılaştırdım.
- **Sonuç:** Eksik değer sayıları doğruydu. `tarih` sütunu dönüştürülmemişti — eksikti.
- **Ne yaptım:** Düzelttim; `pd.to_datetime` satırını ekledim ve tekrar çalıştırdım. Neden: zaman serisi grafiği için tarih tipi şart.

---

## C. İyi prompt iskeleti (6 parça)

Kötü prompt: "Bana iklim projesi için kod yaz."

İyi prompt şu altı parçayı içerir:

```
1. ROL      : "Sen bir lise öğrencisine yardım eden veri analisti gibi davran."
2. BAĞLAM   : "Elimde X verisi var. Sütunlar: ... Amacımız ..."
3. GÖREV    : "Şunu yap: ..." (tek ve net fiil)
4. KISITLAR : "Şunları kullanma / ekleme / uydurma. Sadece ..."
5. ÇIKTI    : "Şu formatta ver: kod / tablo / 5 madde / 150 kelime"
6. DOĞRULAMA: "Varsayım yaptığın yerleri ayrıca listele ki kontrol edebileyim."
```

6. madde çoğu takımın atladığı yerdir ve tam olarak jürinin Ö7'de aradığı şeydir.

---

## D. Sık yapılan hatalar

| Hata | Neden kötü | Yapılacak |
|---|---|---|
| Promptu sonradan yazmak | Hatırlanan prompt gerçek prompt değildir | Yazdığın an kaydet |
| "Çıktı doğruydu" yazmak | Doğrulama kanıtı yok | Nasıl kontrol ettiğini yaz |
| Sadece başarılı promptları yazmak | Şüpheli görünür, Ö7'yi düşürür | En az bir ✏️/❌ kayıt koy |
| Prompt metnini özetlemek | Jüri promptu göremez | Tam metni kod bloğunda ver |
| Kişisel veri yazmak | Kural ihlali, ölçüt 1 puan | Kurgusal isim/veri kullan |
| Aynı 3 kişinin aynı promptu yazması | Tekrar, katkı görünmez | Farklı fazlara dağılın |
