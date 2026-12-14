"""Ham CSV'lerden asistan için kısa, hazır cevaplar üretir.

Girdi : data/raw/kaggle/**  (weather, solar radiation, hava kalitesi, tüketim, saatlik piyasa)
Cikti : tools/csv_facts.json   {id: {text, kaynak, uyari?}}

04_build_index.py bu dosyayı index.html'e gömer; asistan bu metinleri olduğu gibi kullanır.
Sayılar burada bir kez hesaplanır, tarayıcıda yeniden hesap yapılmaz.

Calistir: python tools/07_csv_facts.py
"""

import json
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "kaggle"
OUT = ROOT / "tools" / "csv_facts.json"


def tr(x, d=1):
    """Türkçe sayı biçimi: 1234.5 -> 1.234,5"""
    s = ("{:,." + str(d) + "f}").format(float(x) if d else round(float(x)))
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def fact(text, kaynak, uyari=None):
    d = {"text": text, "kaynak": kaynak}
    if uyari:
        d["uyari"] = uyari
    return d


def weather():
    f = RAW / "weather_istanbul" / "weather.csv"
    if not f.exists():
        return None
    df = pd.read_csv(f, encoding="utf-8-sig")
    if "temp" not in df.columns:
        return None
    t = df["temp"].mean()
    hum = df["humidity"].mean() if "humidity" in df.columns else None
    cloud = df["cloudcover"].mean() if "cloudcover" in df.columns else None
    precip = df["precip"].sum() if "precip" in df.columns else None
    rad = df["solarradiation"].mean() if "solarradiation" in df.columns else None
    n = len(df)
    parts = ["İstanbul için veri seti %s gün içeriyor." % tr(n, 0), "Ortalama sıcaklık %s °C" % tr(t)]
    if hum is not None:
        parts.append("ortalama nem %%%s" % tr(hum, 0))
    if cloud is not None:
        parts.append("ortalama bulutluluk %%%s" % tr(cloud, 0))
    if rad is not None:
        parts.append("ortalama günlük ışınım %s W/m²" % tr(rad, 0))
    if precip is not None:
        parts.append("toplam yağış %s mm" % tr(precip, 0))
    return fact(" ".join(parts) + ".", "Kaggle: Weather in Istanbul (günlük, 2021) — weather.csv",
                "Bu setin bulutluluk ve sıcaklık değerleri panel kaybı (derating) için kullanıldı; resmî istasyon verisi değil.")


def solar_radiation():
    f = RAW / "solar_radiation_dataset" / "2017_2019.csv"
    if not f.exists():
        return None
    df = pd.read_csv(f)
    need = {"GHI", "Clearsky GHI"}
    if not need.issubset(df.columns):
        return None
    # veri 15 dakikalık; toplam enerji için zaman adımı ile çarpılır
    ts = pd.to_datetime(dict(year=df.Year, month=df.Month, day=df.Day, hour=df.Hour, minute=df.Minute))
    dt_h = ts.diff().dt.total_seconds().div(3600.0)
    dt_h = dt_h.fillna(dt_h.median())
    ghi_y = (df["GHI"] * dt_h).groupby(df["Year"]).sum() / 1000.0   # kWh/m2 / yıl
    cs = df[df["Clearsky GHI"] > 0]
    ratio = (cs["GHI"] / cs["Clearsky GHI"]).mean() * 100
    years = ", ".join("%s: %s kWh/m²" % (int(y), tr(v, 0)) for y, v in ghi_y.items())
    peak = ghi_y.idxmax()
    return fact(
        "Üçüncü ışınım kaynağı (15 dakikalık ölçüm) yıllık GHI toplamı: %s. Açık gökyüzü oranı "
        "(GHI / Clear-sky GHI) ortalama %%%s. En yüksek yıl %s." % (years, tr(ratio, 0), int(peak)),
        "Kaggle: Solar Radiation and Meteorological Dataset (saatlik, 2017–2019) — 2017_2019.csv",
        "Bu setin konumu doğrulanmadı; bu yüzden 'Türkiye verisi' denemez. Sadece üçüncü kaynak kontrolü olarak kullanıldı.",
    )


def air_quality():
    f = RAW / "marmara_air_quality_kandilli" / "Marmara_THMOPEN_Hava_Kalitesi_2024 (1).csv"
    if not f.exists():
        return None
    df = pd.read_csv(f, encoding="utf-8-sig")
    col = "PM10 (µg/m³)"
    if col not in df.columns:
        return None
    pm = pd.to_numeric(df[col], errors="coerce").dropna()
    if not len(pm):
        return None
    return fact(
        "İstanbul Kandilli hava kalitesi setinde PM10 ortalaması %s µg/m³, en yüksek değer %s µg/m³ (%s ölçüm). "
        "Toz, panelde tozlanma (soiling) kaybı yapar; bu yüzden PR varsayımında pay bırakıldı."
        % (tr(pm.mean(), 1), tr(pm.max(), 1), tr(len(pm), 0)),
        "Kaggle: Marmara Air Quality Data 2024 – Istanbul Kandilli (MIT) — CSV",
    )


def consumption():
    f = RAW / "hourly_power_consumption_tr" / "RealTimeConsumption-01012016-04082020.csv"
    if not f.exists():
        return None
    df = pd.read_csv(f, encoding="utf-8-sig")
    df.columns = [c.strip().strip('"') for c in df.columns]
    if "Date" not in df.columns:
        return None
    val = [c for c in df.columns if "Consumption" in c][0]
    df["v"] = pd.to_numeric(df[val].astype(str).str.replace(",", "", regex=False), errors="coerce")
    df["d"] = pd.to_datetime(df["Date"], format="%d.%m.%Y", errors="coerce")
    df = df.dropna(subset=["d", "v"])
    yearly = df.groupby(df["d"].dt.year)["v"].sum() / 1e6      # TWh
    txt = ", ".join("%s: %s TWh" % (y, tr(v, 1)) for y, v in yearly.items())
    peak_row = df.loc[df["v"].idxmax()]
    return fact(
        "Saatlik tüketim setinde yıllık toplam elektrik tüketimi: %s. En yüksek saatlik tüketim %s MWh (%s)."
        % (txt, tr(peak_row["v"], 0), peak_row["d"].strftime("%d.%m.%Y")),
        "Kaggle: Hourly Power Consumption of Turkey 2016–2020 (EXIST açık veri) — CSV",
    )


def market():
    f = RAW / "hourly_energy_tr_2018_2023" / "full_data.csv"
    if not f.exists():
        return None
    df = pd.read_csv(f)
    if "TRY/MWh" not in df.columns:
        return None
    df["ts"] = pd.to_datetime(df["time"], format="%d:%m:%Y:%H:%M", errors="coerce")
    df = df.dropna(subset=["ts"])
    col = pd.to_numeric(df["TRY/MWh"], errors="coerce")
    imax = col.idxmax()
    y23 = df[df["ts"].dt.year == 2023]
    p23 = pd.to_numeric(y23["TRY/MWh"], errors="coerce").mean()
    return fact(
        "Saatlik piyasa setinde ortalama PTF %s TL/MWh. 2023 ortalaması %s TL/MWh. "
        "En yüksek saatlik fiyat %s TL/MWh (%s). Elektrik fiyatı yıldan yıla çok değiştiği için geri ödeme hesabı fiyata duyarlıdır."
        % (tr(col.mean(), 0), tr(p23, 0), tr(col.max(), 0), df.loc[imax, "ts"].strftime("%d.%m.%Y %H:%M")),
        "Kaggle: Hourly energy data, Türkiye 2018–2023 (EPİAŞ/EXIST, CC BY-SA 4.0) — full_data.csv",
        "PTF toptan fiyattır; ev abonesinin ödediği fiyat değildir.",
    )


def main():
    out = {}
    for key, fn in (("hava", weather), ("gunes_verisi", solar_radiation),
                    ("toz", air_quality), ("talep", consumption), ("piyasa", market)):
        try:
            r = fn()
        except Exception as exc:                      # CSV bozuksa build durmasın
            print("atlandi (%s): %s" % (key, exc))
            continue
        if r:
            out[key] = r
            print("%-12s %s..." % (key, r["text"][:70]))
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\nyazildi: %s (%d kayit, %.0f KB)" % (OUT.name, len(out), OUT.stat().st_size / 1024))


if __name__ == "__main__":
    main()
