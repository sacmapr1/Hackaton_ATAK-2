"""Asistan için küçük niyet modelini eğitir (API anahtarı yok).

Yöntem: soru şablonlarından yapay eğitim seti → kelime çantası + Naive Bayes.
Model sadece SORU TİPİNİ bulur. Sayıları arayüz veriden hesaplar.

Girdi : public/data/provinces.json (il adları)
Cikti : tools/qa_model.json   {intents, vocab, prior, weights, threshold, accuracy}

Calistir: python tools/08_qa_train.py
"""

import json
import pathlib
import random
import re

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "qa_model.json"
PROV_JSON = ROOT / "public" / "data" / "provinces.json"

TR = str.maketrans({"İ": "i", "I": "ı", "Ş": "ş", "Ğ": "ğ", "Ü": "ü", "Ö": "ö", "Ç": "ç"})
TOKEN_RE = re.compile(r"[^0-9a-zçğıöşü]+")
MONTHS = ["ocak", "şubat", "mart", "nisan", "mayıs", "haziran",
          "temmuz", "ağustos", "eylül", "ekim", "kasım", "aralık"]
ALIAS = {"afyon": "Afyonkarahisar", "urfa": "Şanlıurfa", "maraş": "Kahramanmaraş", "antep": "Gaziantep"}


def tokenize(text):
    return [t for t in TOKEN_RE.split(text.translate(TR).lower()) if len(t) > 1]


TEMPLATES = {
    "il_egim": ["{il} için optimum eğim kaç derece", "{il} panel eğimi ne olmalı",
                "{il} en iyi eğim açısı", "{il} kaç derece eğilmeli", "{il} eğim açısı nedir",
                "{il} için doğru açı", "{il} paneller hangi açıyla kurulmalı", "{il} eğim önerisi",
                "{il} optimum tilt", "{il} açı hesabı yap", "{il} paneller hangi yone bakmali",
                "{il} azimut kac olmali", "{il} panel yonu ne olmali"],
    "il_verim": ["{il} yıllık verim ne kadar", "{il} kaç kwh üretir", "{il} yıllık üretim potansiyeli",
                 "{il} poa değeri nedir", "{il} güneş potansiyeli", "{il} metrekare başına ışınım",
                 "{il} kwh kwp başına", "{il} elektrik üretimi", "{il} yıllık kwh", "{il} verimi kaç",
                 "{il} yilda ne kadar elektrik uretirim"],
    "tek_eksen": ["{il} tek eksen kazanç", "{il} tracker ne kazandırır", "{il} motorlu takip kazancı",
                  "{il} tek eksenli takip yüzde kaç", "{il} güneş takip sistemi faydası",
                  "tek eksen {il} kazancı nedir", "{il} motor takip kazancı",
                  "{il} tek eksen kaç kwh ekler", "{il} tracker yüzde", "{il} hareketli panel kazancı"],
    "cift_eksen": ["{il} çift eksen kazanç", "{il} iki eksenli takip ne kazandırır",
                   "{il} tam takip sistemi kazancı", "{il} çift eksen yüzde kaç", "{il} dual axis kazancı",
                   "{il} çift eksenli panel faydası", "{il} çift eksen kaç kwh ekler", "{il} tam takip yüzde",
                   "{il} çift eksenli takip farkı", "{il} çift motor kazancı",
                   "{il} cift eksenli takip tek eksene gore ne kadar fazla"],
    "mevsimlik": ["{il} mevsimlik ayar kazancı", "yılda iki kez eğim değiştirmek {il} ne kazandırır",
                  "{il} kış yaz açısı farkı", "{il} mevsimlik eğim yüzde", "{il} elle ayar kazancı",
                  "{il} mevsimlik tilt", "{il} yaz kış panel açısı kazanç", "{il} mevsimlik ayar yeterli mi",
                  "{il} iki konumlu ayar", "{il} kış ayarı faydası"],
    "karsilastir": ["{a} ile {b} karşılaştır", "{a} mı {b} mi daha iyi", "{a} ve {b} arasında fark",
                    "{a} yerine {b} olsa ne olur", "{a} {b} kıyasla", "{a} ile {b} verim farkı",
                    "hangisi daha iyi {a} {b}", "{a} ve {b} poa kıyas",                     "{a} mı {b} mı kazandırır",
                    "{a} {b} karşılaştırması yap", "{a} ile {b} hangisinden fazla elektrik gelir"],
    "en_iyi": ["en yüksek verim hangi il", "hangi il en iyi", "en çok üreten il hangisi",
               "en iyi güneş potansiyeli nerede", "en verimli il", "en yüksek poa hangi ilde",
               "türkiyede en iyi ges nerede", "en yüksek kwh kwp hangi il", "en uygun il hangisi",
               "en çok kazandıran il", "en cok verim alan il hangisi", "en fazla ureten il hangisi"],
    "en_kotu": ["en düşük verim hangi il", "en kötü il", "en az üretim nerede", "en düşük poa hangi il",
                "en verimsiz il hangisi", "en düşük kwh kwp", "nerede ges kurmamalıyım", "en zayıf il",
                "en az güneş alan il", "son sıradaki il"],
    "geri_odeme": ["{il} geri ödeme kaç yıl", "{il} motor kaç yılda amorti eder", "{il} yatırım geri dönüşü",
                   "{il} amortisman süresi", "{il} tracker kendini kaç yılda öder", "{il} motor maliyeti geri ödeme",
                   "{il} kaç yılda kara geçer", "{il} geri ödeme hesabı", "{il} yatırım kaç yılda döner",
                   "{il} motor farkı kaç yıl"],
    "co2": ["{il} karbon tasarrufu", "{il} co2 ne kadar azaltır", "{il} emisyon tasarrufu", "{il} 50 kwp co2",
            "co2 hesabı {il}", "{il} karbon ayak izi", "{il} yıllık co2", "{il} çevre faydası",
            "{il} kaç ton karbon", "{il} emisyon"],
    "aylik_takvim": ["{il} {ay} ayı eğim", "{il} {ay} kaç derece olmalı", "{ay} ayında {il} panel açısı",
                     "{il} aylık en iyi eğim", "{il} {ay} en iyi açı", "{il} aylık eğim takvimi",
                     "{il} {ay} ayı açısı nedir", "{il} mevsimlik takvim", "{il} {ay} eğimi kaç olmalı",
                     "{ay} için {il} açı önerisi"],
    "dogrulama": ["model ne kadar doğru", "pvgis farkı nedir", "hangi illerde sapma büyük", "doğrulama sonucu",
                  "modelin hatası yüzde kaç", "pvgis ile uyum", "en çok sapan iller", "doğruluk testi",
                  "model güvenilir mi", "hata payı nedir"],
    "ulusal_fiyat": ["ortalama elektrik fiyatı", "ptf nedir", "tl mwh ortalama", "piyasa takas fiyatı",
                     "elektrik fiyatı ne kadar", "fiyat serisi", "ortalama fiyat kaç tl", "toptan fiyat ortalaması",
                     "mwh fiyatı", "fiyat verisi nedir"],
    "ulusal_uretim": ["türkiye güneş üretimi", "ulusal üretim profili", "saatlik üretim eğrisi",
                      "2019 yılı güneş üretimi", "aylık üretim mwh", "türkiyede güneş ne kadar üretiyor",
                      "üretim trendi", "yıllara göre güneş üretimi", "güneş üretimi kaç twh",
                      "üretim profili nasıl", "güneşin ürettiği elektrik ne kadar", "ulkede gunes elektrigi uretimi yillara gore"],
    "hava": ["istanbul hava durumu", "sıcaklık verisi", "bulutluluk nedir", "yağış verisi", "hava verisi",
             "nem ortalama", "istanbul iklim verisi", "sıcaklık kaç derece", "bulutluluk oranı",
             "hava sıcaklığı ortalaması", "{il} sicaklik ve yagis ortalamasi", "{il} iklim ortalamalari ne"],
    "talep": ["elektrik tüketimi", "talep verisi", "tüketim artışı", "yıllık tüketim twh",
              "en yüksek tüketim saat", "türkiye elektrik talebi", "tüketim büyümesi", "ne kadar tüketim var",
              "yük eğrisi", "talep kaç twh"],
    "toz": ["pm10 değeri", "hava kalitesi", "tozlanma kaybı", "toz verisi", "partikül", "istanbul hava kalitesi",
            "tozlanma ne kadar", "pm10 ortalaması", "kirlilik verisi"],
    "gunes_verisi": ["ışınım verisi", "ghi dni dhi", "üçüncü ışınım kaynağı", "clear sky", "güneş verisi nereden",
                     "açık gökyüzü oranı", "solar radyasyon verisi", "ışınım kaynağı doğrulanmış mı",
                     "15 dakikalık veri", "güneş ölçümü var mı", "isinim olcumleri guvenilir mi acik gokyuzu orani ne"],
    "piyasa": ["en yüksek fiyat", "2023 fiyatı", "ptf 2023", "fiyat serisi maksimum", "en pahalı saat",
               "fiyat tepe değeri", "2023 ortalama fiyat", "fiyat ne kadar arttı"],
    "tanim": ["poa nedir", "pr nedir", "azimut ne demek", "tracker nedir", "ghi nedir", "dni nedir", "dhi nedir",
              "eğim açısı nedir", "mevsimlik ayar nedir", "performans oranı ne demek", "sabit sistem nedir",
              "difüz ışınım nedir", "anizotropi nedir"],
    "veri_yok": ["rüzgar verisi var mı", "hidroelektrik verisi", "nüfus verisi var mı", "yağış tahmini",
                 "2030 fiyat tahmini", "kömür santrali verisi", "gıda verisi var mı", "atık verisi var mı",
                 "yarın hava nasıl", "borsa tahmini", "arazi verisi var mı", "uydu görüntüsü var mı",
                 "panel fiyatı var mı", "kurulum maliyeti verisi"],
    "boyut": ["kaç panel kurmalıyım", "10 kwp kaç panel", "panel sayısı nasıl hesaplanır", "kaç panel gerekir",
              "çatıya kaç panel sığar", "panel adedi nasıl bulunur", "50 kwp için kaç panel", "kaç modül lazım",
              "panel sayısı kaç olmalı", "kaç panel almam gerek"],
    "yardim": ["ne sorabilirim", "yardım", "örnek soru", "neler yapabilirsin", "nasıl kullanılır", "komutlar",
               "neler biliyorsun", "asistan ne yapar", "başla", "test sorusu"],
}

ALPHA = 1.0
SEED = 7
CAP_PER_INTENT = 700


def build_samples(provinces):
    rnd = random.Random(SEED)
    samples = []
    for intent, tpls in TEMPLATES.items():
        rows = []
        for ti, tpl in enumerate(tpls):
            for pi, prov in enumerate(provinces):
                # il adı bazen kısa takma ad ile sorulur
                use = prov
                for short, full in ALIAS.items():
                    if full == prov and (pi + ti) % 3 == 0:
                        use = short
                text = tpl.replace("{il}", use)
                if "{a}" in tpl:
                    other = provinces[(pi + 13) % len(provinces)]
                    text = text.replace("{a}", use).replace("{b}", other)
                if "{ay}" in tpl:
                    text = text.replace("{ay}", MONTHS[(pi + ti) % 12])
                rows.append(text)
        rnd.shuffle(rows)
        samples.extend((t, intent) for t in rows[:CAP_PER_INTENT])
    return samples


def main():
    provinces = [p["name"] for p in json.loads(PROV_JSON.read_text(encoding="utf-8"))["provinces"]]
    samples = build_samples(provinces)

    intents = sorted(TEMPLATES)
    idx = {c: i for i, c in enumerate(intents)}

    # kelime çantası (ikili: kelime var / yok)
    vocab = {}
    docs = []
    for text, label in samples:
        toks = set(tokenize(text))
        docs.append((toks, idx[label]))
        for t in toks:
            vocab.setdefault(t, len(vocab))
    words = sorted(vocab)
    widx = {w: i for i, w in enumerate(words)}

    # stratified split
    rnd = random.Random(SEED)
    train, test = [], []
    by_class = {}
    for d in docs:
        by_class.setdefault(d[1], []).append(d)
    for c, rows in by_class.items():
        rnd.shuffle(rows)
        cut = int(len(rows) * 0.8)
        train.extend(rows[:cut])
        test.extend(rows[cut:])

    # Naive Bayes
    C, V = len(intents), len(words)
    counts = np.zeros((C, V))
    prior = np.zeros(C)
    for toks, c in train:
        prior[c] += 1
        for t in toks:
            counts[c, widx[t]] += 1
    log_prior = np.log(prior / prior.sum())
    log_like = np.log((counts + ALPHA) / (counts.sum(axis=1, keepdims=True) + ALPHA * V))

    def predict(toks):
        x = log_prior.copy()
        for t in toks:
            j = widx.get(t)
            if j is not None:
                x = x + log_like[:, j]
        e = np.exp(x - x.max())
        p = e / e.sum()
        return int(p.argmax()), float(p.max())

    correct, conf_correct, conf_total = 0, 0, 0
    errors = {}
    thr = 0.5
    for toks, c in test:
        pred, conf = predict(toks)
        ok = pred == c
        correct += ok
        if conf >= thr:
            conf_total += 1
            conf_correct += ok
        if not ok:
            key = (intents[c], intents[pred])
            errors[key] = errors.get(key, 0) + 1

    acc = correct / len(test)
    print("eğitim %d / test %d cümle, %d niyet, %d kelime" % (len(train), len(test), C, V))
    print("doğruluk: %.3f" % acc)
    print("güven >= %.2f olan %d testte doğruluk: %.3f" % (thr, conf_total, conf_correct / max(1, conf_total)))
    print("en sık karışanlar:", sorted(errors.items(), key=lambda kv: -kv[1])[:5])

    model = {
        "intents": intents,
        "vocab": words,
        "prior": [round(float(v), 4) for v in log_prior],
        "weights": [[round(float(v), 3) for v in row] for row in log_like],
        "threshold": thr,
        "accuracy": round(acc, 3),
        "n_train": len(train),
        "n_test": len(test),
    }
    OUT.write_text(json.dumps(model, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("yazildi: %s (%.0f KB)" % (OUT.name, OUT.stat().st_size / 1024))


if __name__ == "__main__":
    main()
