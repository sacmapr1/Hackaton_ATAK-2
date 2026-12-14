# Prompt Book · [Ad Soyad 3]

**Rol notu:** Herkes her işten sorumlu; bu dosya sadece benim yazdığım kayıtları gösterir.
**Önerilen odak:** arayüz/test ve anlatım (Faz 2b–3). Başka prompt kullanırsam buraya eklerim.

| No | Başlık | Faz | Durum |
|---|---|---|---|
| K-05 | Arayüz metinleri ve test senaryosu | Faz 2b · 14.30 | [ ] |
| K-06 | README ve 3 dakikalık sunum metni | Faz 3 · 15.20 | [ ] |

---

### K-05 · Arayüz metinleri ve test senaryosu

> Bu kayıtta araç şu soruyu cevaplamalı: "Kullanıcı ilk 10 saniyede ne olduğunu anlıyor mu, nerede kırılıyor?"

| Alan | Değer |
|---|---|
| Kayıt no | K-05 |
| Kişi | [Ad Soyad 3] |
| Faz / saat | Faz 2b · [ss.dd] |
| Araç ve model | [araç] |
| Amaç | [tek cümle] |
| Durum | [✅ / ✏️ / ❌] |
| Kanıt | [dosya / ekran görüntüsü] |

**Prompt**

```
[Ekranın amacını ve mevcut metinleri yaz. İste:
"Bu ekranı ilk kez gören bir lise öğrencisi için:
1) Başlık, tek cümlelik açıklama ve buton yazıları öner (toplam 40 kelimeyi geçmesin),
2) 5 adımlı test senaryosu yaz: her adımda 'ne yapılır / ne görülmeli',
3) Bu ekranda kullanıcının takılabileceği 3 yer ve çözümü.
Ürünün yapamadığı bir şeyi vaat etme."]
```

**Çıktı özeti**

[2–4 cümle]

**Doğrulama**

- **Nasıl kontrol ettim:** [senaryoyu kendim uyguladım / bir arkadaşa yaptırdım, hangi adımda takıldı]
- **Sonuç:** [metinler net mi, hangi adım kırıldı]
- **Ne yaptım:** [kullandım / düzelttim / reddettim] — [neden]

---

### K-06 · README ve 3 dakikalık sunum metni

> Bu kayıtta araç şu soruyu cevaplamalı: "Projeyi 3 dakikada, yapmadığımız hiçbir şeyi iddia etmeden nasıl anlatırım?"

| Alan | Değer |
|---|---|
| Kayıt no | K-06 |
| Kişi | [Ad Soyad 3] |
| Faz / saat | Faz 3 · [ss.dd] |
| Araç ve model | [araç] |
| Amaç | [tek cümle] |
| Durum | [✅ / ✏️ / ❌] |
| Kanıt | [dosya / ekran görüntüsü] |

**Prompt**

```
[Projenin kısa gerçek durumunu yaz: ne çalışıyor, ne çalışmıyor, hangi veri.
İste:
"3 dakikalık sunum metni yaz. Sıra: problem (30 sn) → veri (30 sn) →
çözüm/demo (60 sn) → etki (30 sn) → sınırlılık (30 sn). Toplam 380–420 kelime.
Sadece sana verdiğim bilgileri kullan; çalışmayan özelliği 'çalışıyor' diye yazma.
Sonunda jüriden gelebilecek 5 zor soruyu ve birer cümlelik cevabı listele."]
```

**Çıktı özeti**

[2–4 cümle]

**Doğrulama**

- **Nasıl kontrol ettim:** [metni yüksek sesle okudum, süre tuttum: ... / koddaki gerçek özelliklerle karşılaştırdım]
- **Sonuç:** [süre tuttu mu, abartılı iddia var mı]
- **Ne yaptım:** [kullandım / düzelttim / reddettim] — [neden]

---

## Kişisel kontrol

- [ ] İki kayıtta da 5 zorunlu alan dolu (araç, amaç, prompt, çıktı, doğrulama)
- [ ] Sunum metni ile prototipin gerçekten yaptıkları tutarlı
- [ ] En az bir kayıtta ✏️ veya ❌ var
- [ ] Promptlarda kişisel veri / gerçek kişi görseli yok
- [ ] Kullandığım araçlar `yz-kullanim-beyani.md` içinde de yazılı
