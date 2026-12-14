# Prompt Book · [Ad Soyad 2]

**Rol notu:** Herkes her işten sorumlu; bu dosya sadece benim yazdığım kayıtları gösterir.
**Önerilen odak:** veri analizi ve prototip kodu (Faz 2a–2b). Başka prompt kullanırsam buraya eklerim.

| No | Başlık | Faz | Durum |
|---|---|---|---|
| K-03 | Grafik üretimi ve eksen kontrolü | Faz 2a · 11.20 | [ ] |
| K-04 | Hata ayıklama / prototip iskeleti | Faz 2b · 14.00 | [ ] |

---

### K-03 · Grafik üretimi ve eksen kontrolü

> Bu kayıtta araç şu soruyu cevaplamalı: "Veriden çıkan grafik, iddiamızı gerçekten gösteriyor mu?"

| Alan | Değer |
|---|---|
| Kayıt no | K-03 |
| Kişi | [Ad Soyad 2] |
| Faz / saat | Faz 2a · [ss.dd] |
| Araç ve model | [araç] |
| Amaç | [tek cümle] |
| Durum | [✅ / ✏️ / ❌] |
| Kanıt | [dosya / ekran görüntüsü] |

**Prompt**

```
[Verinin sütun adlarını ve satır sayısını yaz. İste:
"Bu veriden 2 grafik üreten Python kodu yaz (matplotlib). Grafik 1: [...],
Grafik 2: [...]. Kurallar: eksen adları ve birim yazılsın, başlık iddiayı
söylesin, eksik satırlar grafiğe girmesin, renkler yazdırınca da okunsun.
Kod çalıştırılabilir tek dosya olsun. Veride olmayan değer üretme."]
```

**Çıktı özeti**

[2–4 cümle]

**Doğrulama**

- **Nasıl kontrol ettim:** [grafikteki 2–3 değeri CSV'den elle bulup karşılaştırdım / eksen birimlerini kaynakla eşleştirdim]
- **Sonuç:** [sayılar tutuyor mu, eksen yanlış mı, eksik satır sızmış mı]
- **Ne yaptım:** [kullandım / düzelttim / reddettim] — [neden]

---

### K-04 · Hata ayıklama / prototip iskeleti

> Bu kayıtta araç şu soruyu cevaplamalı: "Çalışmayan kısmı, kodu ezberlemeden nasıl düzeltirim?"

| Alan | Değer |
|---|---|
| Kayıt no | K-04 |
| Kişi | [Ad Soyad 2] |
| Faz / saat | Faz 2b · [ss.dd] |
| Araç ve model | [araç] |
| Amaç | [tek cümle] |
| Durum | [✅ / ✏️ / ❌] |
| Kanıt | [dosya / ekran görüntüsü] |

**Prompt**

```
[Hata mesajının tamamını + ilgili 10–20 satır kodu yapıştır. İste:
"Bu hata neden çıkıyor? Önce 2 olası nedeni sırala, sonra en olası nedeni
tek paragrafta açıkla. Sonra en küçük düzeltmeyi göster (diff gibi).
Kodun tamamını yeniden yazma. Çözümü doğrulamak için hangi komutu
çalıştırmam gerektiğini söyle."]
```

**Çıktı özeti**

[2–4 cümle]

**Doğrulama**

- **Nasıl kontrol ettim:** [düzeltmeyi uyguladım, komutu çalıştırdım, çıktı: ...]
- **Sonuç:** [hata geçti mi, yeni hata çıktı mı]
- **Ne yaptım:** [kullandım / düzelttim / reddettim] — [neden]

---

## Kişisel kontrol

- [ ] İki kayıtta da 5 zorunlu alan dolu (araç, amaç, prompt, çıktı, doğrulama)
- [ ] Kod içeren çıktılar gerçekten çalıştırıldı ve kanıtı yazıldı
- [ ] En az bir kayıtta ✏️ veya ❌ var
- [ ] Promptlarda API anahtarı, parola, kişisel veri yok
- [ ] Kullandığım araçlar `yz-kullanim-beyani.md` içinde de yazılı
