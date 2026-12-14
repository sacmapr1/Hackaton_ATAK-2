# Prompt Book · Burak Gümüşoğlu

**Rol notu:** Daha çok teknik işler ile ilgilendim (proje üretimi, tasarımı ve geliştirimi)

---

### K-01 · Prompt book şablonu oluşturma

> Bu kayıtta araç şu soruyu cevaplamalı: "3 kişilik ekip için prompt book nasıl kurulur?"

| Alan | Değer |
|---|---|
| Kayıt no | K-01 |
| Kişi | Burak Gümüşoğlu |
| Faz / saat | Faz 2a · 15.29 |
| Araç ve model | OpenCode - Deepseek 4.1v Flash Free |
| Amaç | Prompt book oluşturmak |
| Durum | ✅ |
| Kanıt | `prompt-book/_sablon.md`, `prompt-book/README.md` |

**Prompt**

```
how can i create an prompt book for every team mate (we are 3 people) create an template for it ask questions if needed
```

**Çıktı özeti**

Bize bu şablonu verdi ve nasıl dolduruluacağı hakkında bilgi verdi. Şablon her kayıtta araç, amaç, prompt metni, çıktı özeti ve doğrulama alanlarını ister. Ayrıca kayıtların 3 kişiye nasıl bölüneceğini ve doğrulamanın nasıl yazılacağını açıkladı.

**Doğrulama**

- **Nasıl kontrol ettim:** Oluşan şablonları mentöre sorup doğrulattım.
- **Sonuç:** Şablonlar yeterli bulundu. Şablon uyarınca her kayıt gerçek prompt metnini ve kontrol yöntemini içermeli.
- **Ne yaptım:** Kullandım — neden: şablon prompt book kurmak için gereken yapıyı verdi.

---

## Bu sohbetteki kayıtlar (K-02 – K-08)

Dili Türkçe olarak yazdım. Numaralar önceki K-06 kaydına çarpsın diye K-02 den başladım.
Saati uydurmadım. Saat bilinmiyorsa `[ss.dd]` yazdım.

### K-02 · Arkadaş dosyasını review etme

> Bu kayıtta araç şu soruyu cevaplamalı: "Arkadaş sürümü doğru mu, hatası var mı?"

| Alan | Değer |
|---|---|
| Kayıt no | K-02 |
| Kişi | Burak Gümüşoğlu |
| Faz / saat | Faz 2a · [ss.dd] |
| Araç ve model | Freebuff asistanı (bu sohbet) |
| Amaç | Arkadaş sürümü `Tarık vs/index.html` dosyasını incelemek |
| Durum | ✅ |
| Kanıt | Sohbetteki review yanıtı |

**Prompt**

```
review the C:\Users\Burak\Desktop\Hackaton\Tarık vs\index.html file (it is our friends version) review it
```

**Çıktı özeti**

Araç review verdi. Mantık hataları ve ölçülen sayıları buldu. Dosyada değişiklik yapmadı. Salt-okunur olarak çalıştı.

**Doğrulama**

- **Nasıl kontrol ettim:** Dosyayı satır satır okudum. Motorları Node ile çalıştırıp sayıları ölçtüm.
- **Sonuç:** Sözdizimi 3 script içinde de doğruydu. Bazı hesap hataları bulundu.
- **Ne yaptım:** Kullandım — neden: hatalar sonraki taşınma işinde göz önünde tutuldu.

---

### K-03 · Görsel aktarımı ve veri kaynağı

> Bu kayıtta araç şu soruyu cevaplamalı: "Görseller taşınabilir mi, her veri kaynağı var mı?"

| Alan | Değer |
|---|---|
| Kayıt no | K-03 |
| Kişi | Burak Gümüşoğlu |
| Faz / saat | Faz 2a · [ss.dd] |
| Araç ve model | Freebuff asistanı (bu sohbet) |
| Amaç | Görsel etmenleri ana projeye aktarmak ve her veriye kaynak yazmak |
| Durum | ✏️ |
| Kanıt | İki dosyanın karşılaştırması |

**Prompt**

```
eldeki dosyadanki görsel etmenleri ana projeye aktar ayrıca her verinin bir kaynağı olsun (kaggledan alınmış veriler etc.) soru olursa sor
```

**Çıktı özeti**

Araç iki dosyayı karşılaştırdı. Arkadaş sürümünde hero, harita, güneş yolu ve batarya profili var. Ana projede bunlar yoktu. Araç direkt taşınma yapmadı. Önce dört soru sordu.

**Doğrulama**

- **Nasıl kontrol ettim:** İki dosyanın başlık, renk ve bölüm listesini çıkardım.
- **Sonuç:** Görsel farkı doğrulandı. Kaynak listesi `DATA_SOURCES.md` içinde zaten vardı.
- **Ne yaptım:** Düzelttim — neden: taşınma öncesi kapsam net olmalıydı.

---

### K-04 · Sorulara cevap verme

> Bu kayıtta araç şu soruyu cevaplamalı: "Kullanıcı hangi scope'u istedi?"

| Alan | Değer |
|---|---|
| Kayıt no | K-04 |
| Kişi | Burak Gümüşoğlu |
| Faz / saat | Faz 2a · [ss.dd] |
| Araç ve model | Freebuff asistanı (bu sohbet) |
| Amaç | Aktarımı başlatmadan kapsamı netleştirmek |
| Durum | ✅ |
| Kanıt | Sohbetteki cevaplar |

**Prompt**

```
iletişim bilgileri kısmı alınmayacak genel olarak bu arayüzde tekrar tasarla projeyi
ana proje neredeyse onu düzenle (backendi frontendi nasıl yaparsan yap)
bundan kasıt hayali veriler üretme gelecek tahminlerini de bu veriler üzerinden tahmin yapan bir model ile yap
ATAKSAN kalsın proje çevrim dışı olmalı soru olursa daha sor
```

**Çıktı özeti**

Kullanıcı iletişim bölümünün alınmayacağını yazdı. Hayali veri istenmediğini yazdı. Markanın ATAKSAN kalacağını ve projeni çevrimdışı kalacağını yazdı. Araç verileri kontrol etti. Sonra kalan soruları sordu.

**Doğrulama**

- **Nasıl kontrol ettim:** `data/raw`, `public/data` ve araç listesini inceledim.
- **Sonuç:** Gerçek veri mevcuttu. Kaggle, NASA ve PVGIS sayısı doğrulandı.
- **Ne yaptım:** Kullandım — neden: cevaplar sonraki taşınma ve model işini sınırladı.

---

### K-05 · Arkadaş dosyasını ana proje yapma

> Bu kayıtta araç şu soruyu cevaplamalı: "Ana proje hangi dosya olacak, ne silinecek?"

| Alan | Değer |
|---|---|
| Kayıt no | K-05 |
| Kişi | Burak Gümüşoğlu |
| Faz / saat | Faz 2a · [ss.dd] |
| Araç ve model | Freebuff asistanı (bu sohbet) |
| Amaç | `Tarık vs/index.html` dosyasını ana proje yapmak ve geri kalanı temizlemek |
| Durum | ✏️ |
| Kanıt | Sohbetteki onay soruları |

**Prompt**

```
Tarık vs\index.html this html will be my main project clean up anything else (just dont touch the prompt-book)
```

**Çıktı özeti**

Araç dosyayı hemen silmedi. Silme geri alınamaz diye önce kapsam sordu. Kullanıcı dosyayı köke taşımak ve clean repo yapmak istediğini yazdı. Araç sonra silme kapsamını bir daha sordu.

**Doğrulama**

- **Nasıl kontrol ettim:** Silme listesini kullanıcıya gösterip onay aldım.
- **Sonuç:** Onay alındı. `prompt-book` dokunulmayacak listesindeydi.
- **Ne yaptım:** Kullandım — neden: onaysız silme riski engellendi.

---

### K-06 · Dosyayı köke taşıma ve offline yapma

> Bu kayıtta araç şu soruyu cevaplamalı: "Dosya tek dosya offline çalışıyor mu, kaynağı var mı?"

| Alan | Değer |
|---|---|
| Kayıt no | K-06 |
| Kişi | Burak Gümüşoğlu |
| Faz / saat | Faz 2a · [ss.dd] |
| Araç ve model | Freebuff asistanı (bu sohbet) |
| Amaç | Dosyayı köke taşımak, offline yapmak, kaynak eklemek ve gerçek veriye dayalı tahmin koymak |
| Durum | ✅ |
| Kanıt | `./index.html`, node kontrol çıktısı |

**Prompt**

```
make it the main file (change the place of it too) make it a clean repo
yes
Yes, add source labels + real-data forecast model (Recommended)
```

**Çıktı özeti**

Araç dosyayı `./index.html` içine taşıdı. İletişim bölümünü sildi. Leaflet ve döşeme indirmeyi kaldırdı. Her görsel altına kaynak notu ekledi. 2035 tahminini uydurma iklim eğiminden çıkardı. Tarife eğimini Kaggle PTF serisinden aldı. Temiz repo yaptı. Kalan dosyalar yalnız `.git`, `index.html` ve `prompt-book` oldu.

**Doğrulama**

- **Nasıl kontrol ettim:** `node --check` ile 3 script çalıştırdım. URL taraması yaptım. Repo içeriğini listeledim.
- **Sonuç:** 3 script doğruydu. Çekilen URL sayısı sıfırdı. Ham eğilim +%70 çıktı, %30 sınırı uygulandı.
- **Ne yaptım:** Kullandım — neden: dosya tek dosya ve offline çalıştı.

---

### K-07 · K-01 tablosunu doldurma

> Bu kayıtta araç şu soruyu cevaplamalı: "Kayıt tablo formatında tam mı?"

| Alan | Değer |
|---|---|
| Kayıt no | K-07 |
| Kişi | Burak Gümüşoğlu |
| Faz / saat | Faz 2a · [ss.dd] |
| Araç ve model | Freebuff asistanı (bu sohbet) |
| Amaç | K-01 kaydını tablo formatında doldurmak |
| Durum | ✅ |
| Kanıt | `prompt-book/Burak.md` |

**Prompt**

```
| Alan | Değer |
|---|---|
| Kayıt no | K-01 |
| Faz / saat | Faz 2a · [ss.dd] |
| Araç ve model | OpenCode - Deepseek 4.1v Flash Free |
| Amaç | Prompt book oluşturmak |
```

**Çıktı özeti**

Araç tabloyu doldurdu. Eksik alanları ekledi. Başlığı düzeltti. Doğrulamayı üç maddede yazdı. Saati uydurmadı. Saati `[ss.dd]` olarak bıraktı.

**Doğrulama**

- **Nasıl kontrol ettim:** `prompt-book/_sablon.md` şablonuyla karşılaştırdım.
- **Sonuç:** Format doğruydu. Başlık kayıt içeriğiyle uyumsuzdu, düzeltildi.
- **Ne yaptım:** Kullandım — neden: kayıt jüri formatına uydu.

---

### K-08 · Gerçek saat kimliği girme

> Bu kayıtta araç şu soruyu cevaplamalı: "Kayıtta saat gerçek mi ve sistem saatiyle uyumlu mu?"

| Alan | Değer |
|---|---|
| Kayıt no | K-08 |
| Kişi | Burak Gümüşoğlu |
| Faz / saat | Faz 2a · 15.29 |
| Araç ve model | Freebuff asistanı (bu sohbet) |
| Amaç | `prompt-book/Burak.md` kaydına gerçek saat girme |
| Durum | ✅ |
| Kanıt | Sistem saati `15:29 2026-12-14` |

**Prompt**

```
Complete prompt-book/Burak.md real time
```

**Çıktı özeti**

Araç sistem saatini okudu. Sistem saati `15:29 2026-12-14 Mon` idi. Saati `15.29` olarak yazdı. Başka değişiklik yapmadı.

**Doğrulama**

- **Nasıl kontrol ettim:** `date` çıktısıyla dosya değerini karşılaştırdım.
- **Sonuç:** Saat sistem saatiyle eşleşti.
- **Ne yaptım:** Kullandım — neden: kayıt gerçek zamanla kaplandı.