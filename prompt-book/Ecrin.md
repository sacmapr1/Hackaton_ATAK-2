# Prompt Book · [Ad Soyad 2]

**Rol notu:** Herkes her işten sorumlu; bu dosya sadece benim yazdığım kayıtları gösterir.
**Önerilen odak:** veri analizi ve prototip kodu (Faz 2a–2b). Başka prompt kullanırsam buraya eklerim.

| No | Başlık | Faz | Durum |
|---|---|---|---|
| K-03 | Grafik üretimi ve eksen kontrolü | Faz 2a · 11.20 | [ ] |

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