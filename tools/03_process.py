"""
Adim 3 - Uygulama verisini uret.

Girdi : data/raw/**  (NASA POWER saatlik, PVGIS, Kaggle CSV'leri)
Cikti : public/data/*.json  (Vite uygulamasinin okudugu dosyalar)

Uretilenler
-----------
provinces.json   81 il: koordinat, PVGIS optimum egim/azimut, yillik verim
profiles.json    81 il x 12 ay x 24 saat ortalama GHI/DNI/DHI (TS motoru bunu kullanir)
systems.json     4 montaj tipinin yillik sonucu (sabit / mevsimlik / tek / cift eksen)
national.json    Turkiye saatlik gunes uretimi profili + TL/MWh fiyat (Kaggle/EPIAS)
validation.json  modelin PVGIS'e karsi basarisi

Calistir: python tools/03_process.py
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import datasets  # noqa: E402
import solar  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "public" / "data"
OUT.mkdir(parents=True, exist_ok=True)

DAYS_IN_MONTH = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
MID_MONTH_DOY = [15, 46, 74, 105, 135, 166, 196, 227, 258, 288, 319, 349]

# Sistem performans orani (PR): kablo + inverter + sicaklik + tozlanma kayiplari
PR_DEFAULT = 0.80


# --------------------------------------------------------------- yardimcilar
def annual_poa(ghi, dni, dhi, zen, az, tilt_deg, azi_deg):
    """Yillik duzlem isinimi, kWh/m2."""
    p = solar.poa_hay(ghi, dni, dhi, zen, az,
                      np.radians(tilt_deg), np.radians(azi_deg))
    return float(p.sum()) / 1000.0


def best_tilt(ghi, dni, dhi, zen, az, azi_deg=0.0, lo=0, hi=90, step=1):
    best, bt = -1.0, 0
    for t in range(lo, hi + 1, step):
        v = annual_poa(ghi, dni, dhi, zen, az, t, azi_deg)
        if v > best:
            best, bt = v, t
    return bt, best


def best_tilt_azimuth(ghi, dni, dhi, zen, az, tilt_step=1, azi_step=5):
    best, bt, ba = -1.0, 0, 0
    for t in range(0, 91, tilt_step):
        for a in range(-90, 91, azi_step):
            v = annual_poa(ghi, dni, dhi, zen, az, t, a)
            if v > best:
                best, bt, ba = v, t, a
    return bt, ba, best


def seasonal_tilts(ghi, dni, dhi, zen, az, azi_deg=0.0):
    """Yaz (Nis-Eyl) ve kis (Eki-Mar) icin ayri optimum egim."""
    month = np.array([0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334])  # 0=Oca
    out = {}
    for label, months in (("summer", [4, 5, 6, 7, 8, 9]), ("winter", [1, 2, 3, 10, 11, 12])):
        best, bt = -1.0, 0
        for t in range(0, 91, 1):
            tot = 0.0
            for m in months:
                sel = (doy_period >= month[m - 1] + 1) & (doy_period <= month[m - 1] + DAYS_IN_MONTH[m - 1])
                p = solar.poa_hay(ghi[sel], dni[sel], dhi[sel], zen[sel], az[sel],
                                  np.radians(t), np.radians(azi_deg))
                tot += float(p.sum())
            if tot > best:
                best, bt = tot, t
        out[label] = bt
    return out


# ------------------------------------------------------------------- iskelet
def build_province(p, pvgis, doy_period):
    f = RAW / "nasa" / f"nasa_{datasets.norm(p['name'])}_2023.json"
    if not f.exists():
        return None
    d = datasets.load_nasa(f)
    zen, az = solar.solar_position_vec(p["lat"], p["lon"], d["doy"], d["hour_utc"])

    ghi, dni, dhi = d["ghi"], d["dni"], d["dhi"]

    # --- 12 x 24 ortalama profil (ay, etiket saati) ---
    # doy -> ay (pandas/numpy datetime kullanmadan, sade)
    cum = np.cumsum([0] + DAYS_IN_MONTH)          # 0,31,59,...
    month = np.clip(np.searchsorted(cum, d["doy"], side="right"), 1, 12)
    hour_label = d["hour_utc"] + 1.5
    hour_label = np.round(hour_label).astype(int) % 24

    prof = [[[0.0, 0.0, 0.0] for _ in range(24)] for _ in range(12)]
    cnt = np.zeros((12, 24))
    for i in range(len(ghi)):
        m, h = month[i] - 1, hour_label[i]
        prof[m][h][0] += ghi[i]
        prof[m][h][1] += dni[i]
        prof[m][h][2] += dhi[i]
        cnt[m][h] += 1
    for m in range(12):
        for h in range(24):
            if cnt[m][h]:
                for k in range(3):
                    prof[m][h][k] = round(prof[m][h][k] / cnt[m][h], 1)

    # --- kendi optimumumuz ---
    my_tilt, my_poa = best_tilt(ghi, dni, dhi, zen, az)
    my_tilt_az, my_azi, my_poa2 = best_tilt_azimuth(ghi, dni, dhi, zen, az)

    # --- 4 montaj tipi, saatlik tam cozum ---
    tilt_opt = my_tilt
    poa_fixed = solar.poa_hay(ghi, dni, dhi, zen, az, np.radians(tilt_opt), 0.0)
    poa_single = solar.single_axis_horizontal_ns(zen, az, ghi, dni, dhi)
    poa_vert = solar.single_axis_vertical(zen, az, ghi, dni, dhi, np.radians(tilt_opt))
    poa_dual = solar.dual_axis(zen, az, ghi, dni, dhi)

    seas = seasonal_tilts(ghi, dni, dhi, zen, az)
    poa_seasonal = np.where(
        np.isin(month, [4, 5, 6, 7, 8, 9]),
        solar.poa_hay(ghi, dni, dhi, zen, az, np.radians(seas["summer"]), 0.0),
        solar.poa_hay(ghi, dni, dhi, zen, az, np.radians(seas["winter"]), 0.0),
    )

    def yearly(arr):
        return round(float(arr.sum()) / 1000.0, 1)

    systems = {
        "fixed": {"poa": yearly(poa_fixed), "tilt": tilt_opt, "azimuth": 0},
        "seasonal": {"poa": yearly(poa_seasonal),
                     "tilt_summer": seas["summer"], "tilt_winter": seas["winter"]},
        "single_axis": {"poa": yearly(poa_single)},
        "dual_axis": {"poa": yearly(poa_dual)},
        "vertical_axis": {"poa": yearly(poa_vert)},
    }
    # aylik seri (sabit ve tek eksen) - grafik icin
    monthly = {"fixed": [], "single_axis": []}
    for m in range(1, 13):
        sel = month == m
        monthly["fixed"].append(round(float(poa_fixed[sel].sum()) / 1000, 1))
        monthly["single_axis"].append(round(float(poa_single[sel].sum()) / 1000, 1))

    pvg = pvgis.get(p["name"], {})
    return {
        "plate": None,
        "name": p["name"],
        "lat": round(p["lat"], 4),
        "lon": round(p["lon"], 4),
        "ghi_y": round(float(ghi.sum()) / 1000, 0),
        "dni_y": round(float(dni.sum()) / 1000, 0),
        "t2m_mean": round(float(d["t2m"].mean()), 1),
        "tilt_opt": tilt_opt,
        "azimuth_opt": 0,
        "pvgis_tilt": pvg.get("tilt_opt"),
        "pvgis_azimuth": pvg.get("azimuth_opt"),
        "pvgis_ey_kwh_kwp": pvg.get("E_y_kwh_per_kwp"),
        "profile": prof,
        "systems": systems,
        "monthly": monthly,
    }


def main():
    global doy_period
    geo = datasets.load_json(RAW / "geo" / "provinces_geo.json")
    pvgis = datasets.load_json(RAW / "pvgis" / "provinces_optimal.json")

    plate = {name: i + 1 for i, name in enumerate(sorted(p["name"] for p in geo))}

    provinces, validation = [], []
    for i, p in enumerate(sorted(geo, key=lambda x: x["name"]), 1):
        # seasonal_tilts icin gunluk boyut gerekiyor; gecici olarak saatlik doy kullan
        f = RAW / "nasa" / f"nasa_{datasets.norm(p['name'])}_2023.json"
        if not f.exists():
            continue
        d = datasets.load_nasa(f)
        doy_period = d["doy"]
        r = build_province(p, pvgis, doy_period)
        if r is None:
            continue
        r["plate"] = plate[p["name"]]
        provinces.append(r)

        pv = pvgis.get(p["name"])
        if pv:
            validation.append({
                "name": p["name"],
                "pvgis_tilt": pv["tilt_opt"],
                "our_tilt": r["tilt_opt"],
                "tilt_diff": r["tilt_opt"] - pv["tilt_opt"],
                "pvgis_poa": pv["H_i_y_kwh_m2"],
                "our_poa": round(r["systems"]["fixed"]["poa"], 1),
                "poa_diff_pct": round(
                    (r["systems"]["fixed"]["poa"] - pv["H_i_y_kwh_m2"])
                    / pv["H_i_y_kwh_m2"] * 100, 1),
            })
        print(f"[{i:02d}/81] {p['name']:<16} egim={r['tilt_opt']:>3} "
              f"PVGIS={r['pvgis_tilt']:>3}  sabit={r['systems']['fixed']['poa']:>6.0f} "
              f"tek={r['systems']['single_axis']['poa']:>6.0f} "
              f"cift={r['systems']['dual_axis']['poa']:>6.0f} kWh/m2")

    # --- national.json : Kaggle/EPIAS saatlik uretim + fiyat ---
    nat = {}
    fp = RAW / "kaggle" / "hourly_energy_tr_2018_2023" / "full_data.csv"
    if fp.exists():
        df = pd.read_csv(fp)
        df["ts"] = pd.to_datetime(df["time"], format="%d:%m:%Y:%H:%M")
        df = df.dropna(subset=["solar"])
        df["hour"] = df["ts"].dt.hour
        df["month"] = df["ts"].dt.month
        df["year"] = df["ts"].dt.year
        df["solar"] = pd.to_numeric(df["solar"], errors="coerce").fillna(0)

        hourly = df.groupby("hour")["solar"].mean().reindex(range(24)).fillna(0)
        monthly = df.groupby("month")["solar"].mean().reindex(range(1, 13)).fillna(0)
        by_year = df.groupby("year").agg(
            solar_twh=("solar", lambda s: round(s.sum() / 1e6, 2)),
            total_twh=("total_generation_MWh", lambda s: round(s.sum() / 1e6, 1)),
            ptf_try_mwh=("TRY/MWh", lambda s: round(float(s.mean()), 0)),
        )

        nat = {
            "hours": [round(float(x), 0) for x in hourly.tolist()],
            "monthly_mwh": [round(float(x), 0) for x in monthly.tolist()],
            "years": [{"year": int(y), **{k: (float(v) if k != "year" else int(v))
                                          for k, v in row.items()}}
                      for y, row in by_year.iterrows()],
            "ptf_try_mwh_mean": round(float(df["TRY/MWh"].mean()), 0),
            "source": "Kaggle: Hourly energy data, Türkiye 2018-2023 (EPİAŞ/EXIST), CC BY-SA 4.0",
            # Veri durustlugu: bu kolon Turkiye'nin TAM gunes uretimi degil.
            "caveat": (
                "Bu veri setindeki 'solar' kolonu, Türkiye toplam güneş üretiminin bir alt "
                "kümesini içeriyor: 2022 için 2,8 TWh, resmî toplam ise ~15 TWh. Bu nedenle "
                "kolon yalnızca SAATLİK PROFİL ŞEKLİ ve yıllar arası trend için kullanılır; "
                "'güneşin payı %X' gibi bir oran bu veriden TÜRETİLMEZ."
            ),
        }

    vdf = pd.DataFrame(validation)
    summary = {
        "n": int(len(vdf)),
        "tilt_abs_mean": round(float(vdf["tilt_diff"].abs().mean()), 2),
        "tilt_exact_within_2deg": int((vdf["tilt_diff"].abs() <= 2).sum()),
        "poa_abs_mean_pct": round(float(vdf["poa_diff_pct"].abs().mean()), 1),
        "poa_abs_median_pct": round(float(vdf["poa_diff_pct"].abs().median()), 1),
        "poa_within_5pct": int((vdf["poa_diff_pct"].abs() <= 5).sum()),
        "rows": validation,
    }

    for name, obj in (("provinces.json", {"provinces": provinces}),
                      ("national.json", nat),
                      ("validation.json", summary)):
        (OUT / name).write_text(
            __import__("json").dumps(obj, ensure_ascii=False, separators=(",", ":")),
            encoding="utf-8")
        print(f"yazildi: {OUT / name}  ({(OUT / name).stat().st_size // 1024} KB)")

    print(f"\nDOGRULAMA: {summary['n']} il, egim sapmasi ort {summary['tilt_abs_mean']} derece, "
          f"±2 derece icinde {summary['tilt_exact_within_2deg']}/{summary['n']}, "
          f"POA sapmasi ort {summary['poa_abs_mean_pct']}% "
          f"(medyan {summary['poa_abs_median_pct']}%), "
          f"±%5 icinde {summary['poa_within_5pct']}/{summary['n']}")


if __name__ == "__main__":
    main()
