# Prompt Book · [Ad Soyad 1]

**Rol notu:** Herkes her işten sorumlu; bu dosya sadece benim yazdığım kayıtları gösterir.
**Önerilen odak:** problem tanımı ve veri keşfi (Faz 1). Faz 2–3'te başka prompt kullanırsam buraya eklerim.

| No | Başlık | Faz | Durum |
|---|---|---|---|
| K-01 | Problem cümlesini netleştirme | Faz 1 · 10.10 | [ ] |
| K-02 | Veri seti keşfi ve sütun kontrolü | Faz 1 · 10.40 | [ ] |

---

### K-01 · Problem cümlesini netleştirme

> Bu kayıtta araç şu soruyu cevaplamalı: "Görev Kartındaki problem, tek cümlelik ve ölçülebilir hale nasıl gelir?"

| Alan | Değer |
|---|---|
| Kayıt no | K-01 |
| Kişi | [Ad Soyad 1] |
| Faz / saat | Faz 1 · [ss.dd] |
| Araç ve model | [örn. OpenCode · model adı] |
| Amaç | [tek cümle] |
| Durum | [✅ / ✏️ / ❌] |
| Kanıt | [dosya / ekran görüntüsü] |

**Prompt**

```
[Görev Kartı metnini buraya yapıştır — kişisel veri varsa çıkar.
Sonra şunu iste: "Bu metinden 3 farklı problem cümlesi çıkar; her biri
(1) kimin için, (2) hangi ölçülebilir sonucu değiştiriyor, (3) hangi veriyle
kanıtlanabilir — maddeler halinde. Uydurma bilgi ekleme, sadece metne dayan."]
```

**Çıktı özeti**

[2–4 cümle]

**Doğrulama**

- **Nasıl kontrol ettim:** [Görev Kartı metniyle cümle cümle karşılaştırdım / takım arkadaşlarıma okuttum]
- **Sonuç:** [hangi cümle metne dayanıyor, hangisi varsayım]
- **Ne yaptım:** [birini seçtim / birleştirdim / reddettim] — [neden]

---

### K-02 · Veri seti keşfi ve sütun kontrolü

> Bu kayıtta araç şu soruyu cevaplamalı: "Bu veri seti problemimizi kanıtlamaya yetiyor mu?"

| Alan | Değer |
|---|---|
| Kayıt no | K-02 |
| Kişi | [Ad Soyad 1] |
| Faz / saat | Faz 1 · [ss.dd] |
| Araç ve model | [araç] |
| Amaç | [tek cümle] |
| Durum | [✅ / ✏️ / ❌] |
| Kanıt | [dosya / ekran görüntüsü] |

**Prompt**

```
[Veri setinin başlık satırını ve 5 örnek satırı yapıştır. İste:
"Bu veri setinde hangi sorular cevaplanabilir, hangileri cevaplanamaz?
Sütun sözlüğü çıkar (ad, tip, birim, eksik olabilir mi). En sonda
'bu veriyle üretilebilecek 2 grafik' öner. Veride olmayan bir bilgi uydurma."]
```

**Çıktı özeti**

[2–4 cümle]

**Doğrulama**

- **Nasıl kontrol ettim:** [veri setinin kendi sözlüğü/kaynağı ile karşılaştırdım / birkaç satırı elle hesapladım]
- **Sonuç:** [birimler doğru mu, eksik sütun var mı]
- **Ne yaptım:** [kullandım / düzelttim / reddettim] — [neden]

---

## Kişisel kontrol

- [ ] İki kayıtta da 5 zorunlu alan dolu (araç, amaç, prompt, çıktı, doğrulama)
- [ ] Prompt metinleri kod bloğunda ve eksiksiz
- [ ] En az bir kayıtta ✏️ veya ❌ var
- [ ] Hiçbir promptta kişisel veri yok
- [ ] Kullandığım araçlar `yz-kullanim-beyani.md` içinde de yazılı
