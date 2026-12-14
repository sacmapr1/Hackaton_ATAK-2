"""
Adim 1 - Ham veriyi indir.

Bu script'i ETKINLIKTEN ONCE bir kez calistir. Cikti: data/raw/ altinda
Kaggle ZIP'leri, GeoNames Turkiye dump'i ve PVGIS/NASA POWER JSON'lari.

Kural notu (Sartname 8.2-c): "acik veri setleri bu yasagin disindadir",
yani veriyi onceden indirmek serbest. Kodun kendisi etkinlik gunu yazilir.
"""

import io
import json
import sys
import time
import zipfile
from pathlib import Path

import requests

# Windows konsolu Turkce karakterlerde patlamasin
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
for sub in ("kaggle", "pvgis", "nasa", "geo"):
    (RAW / sub).mkdir(parents=True, exist_ok=True)

UA = {"User-Agent": "hackathon-gunes-acisi/1.0 (educational; contact: team)"}
TIMEOUT = 120


def log(msg):
    print(msg, flush=True)


def _norm(s):
    """Turkce karakterleri sadelestir: İstanbul -> istanbul."""
    table = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
    return s.translate(table).lower()


# --------------------------------------------------------------------------
# 1) Kaggle - sartnamede adi gecen veri setleri (herkese acik, anahtar yok)
# --------------------------------------------------------------------------
KAGGLE = {
    # Sartname TA-1 birincil oneri
    "hourly_energy_tr_2018_2023": "ahmetzamanis/energy-consumption-and-pricing-trkiye-2018-2023",
    # Sartname TA-1 alternatif (EPIAS kaynakli, kaynak bazli uretim)
    "electrical_power_demand_tr": "dharanikra/electrical-power-demand-in-turkey",
    # Sartname TA-1 alternatif (EXIST resmi tuketim)
    "hourly_power_consumption_tr": "hgultekin/hourly-power-consumption-of-turkey-20162020",
    # Sartname TA-3 destek: hava / sicaklik -> panel derating
    "weather_istanbul": "rukenmissonnier/weather-in-istanbul",
    # Sartname TA-3 destek: hava kalitesi -> tozlanma (soiling)
    "marmara_air_quality_kandilli": "pinuto/marmara-air-quality-data-2024-istanbul-kandilli",
    # Ek: gunes radyasyonu + meteoroloji (CC0)
    "solar_radiation_dataset": "ibrahimkiziloklu/solar-radiation-dataset",
}


def download_kaggle(name, ref, outdir):
    dest = outdir / f"{name}.zip"
    if dest.exists() and dest.stat().st_size > 1000:
        log(f"  [skip] {name} zaten var")
        return
    url = f"https://www.kaggle.com/api/v1/datasets/download/{ref}"
    log(f"  [get ] {name}")
    r = requests.get(url, headers=UA, timeout=TIMEOUT)
    r.raise_for_status()
    dest.write_bytes(r.content)
    try:
        with zipfile.ZipFile(io.BytesIO(r.content)) as z:
            names = z.namelist()
            z.extractall(outdir / name)
        log(f"         {len(r.content)//1024} KB, {len(names)} dosya: {names[:6]}")
    except zipfile.BadZipFile:
        log("         (zip degil, ham dosya olarak kaydedildi)")


# --------------------------------------------------------------------------
# 2) GeoNames - 81 il merkezinin koordinatlari (CC BY 4.0, anahtar yok)
# --------------------------------------------------------------------------
def download_geonames():
    dest = RAW / "geo" / "TR.zip"
    if not (dest.exists() and dest.stat().st_size > 1000):
        log("  [get ] GeoNames TR.zip")
        r = requests.get("https://download.geonames.org/export/dump/TR.zip",
                         headers=UA, timeout=TIMEOUT)
        r.raise_for_status()
        dest.write_bytes(r.content)
    with zipfile.ZipFile(dest) as z:
        z.extractall(RAW / "geo")
    rows = []
    with open(RAW / "geo" / "TR.txt", encoding="utf-8") as fh:
        for line in fh:
            p = line.rstrip("\n").split("\t")
            if len(p) < 19:
                continue
            # fcode ADM1 = birinci derece yonetsel birim = il merkezi
            if p[7] == "ADM1":
                rows.append({
                    "geonameid": int(p[0]),
                    "name": p[1],
                    "lat": float(p[4]),
                    "lon": float(p[5]),
                    "admin1": p[10],
                    "population": int(p[14] or 0),
                })
    rows.sort(key=lambda r: r["name"])
    log(f"         ADM1 kaydi: {len(rows)}")
    return rows


# --------------------------------------------------------------------------
# 3) PVGIS - her il icin GERCEK optimum egim + yillik/aylik verim
#    Kaynak: PVGIS-SARAH2 uydu radyasyon veritabani (EU JRC, ucretsiz)
# --------------------------------------------------------------------------
PVGIS = "https://re.jrc.ec.europa.eu/api/v5_2/PVcalc"


def pvgis_optimal(lat, lon, peak=1.0, loss=14.0, angle=None, aspect=None, tries=5):
    params = {
        "lat": round(lat, 4), "lon": round(lon, 4),
        "peakpower": peak, "loss": loss,
        "outputformat": "json", "browser": 0,
    }
    if angle is None:
        params["optimalangles"] = 1
    else:
        params["angle"] = angle
        params["aspect"] = aspect if aspect is not None else 0
    last = None
    for attempt in range(tries):
        try:
            r = requests.get(PVGIS, params=params, headers=UA, timeout=TIMEOUT)
            if r.status_code == 200:
                return r.json()
            if r.status_code in (429, 500, 502, 503, 504):
                last = {"error": r.status_code, "body": r.text[:200]}
            else:
                return {"error": r.status_code, "body": r.text[:200]}
        except requests.RequestException as e:
            last = {"error": "conn", "body": str(e)[:200]}
        wait = 3 * (attempt + 1)
        log(f"        (tekrar deneniyor, {wait}s)")
        time.sleep(wait)
    return last or {"error": "unknown"}


def fetch_pvgis_all(provinces, outdir):
    dest = outdir / "provinces_optimal.json"
    done = {}
    if dest.exists():
        done = json.loads(dest.read_text(encoding="utf-8"))
    log(f"  PVGIS: {len(provinces)} il, mevcut {len(done)}")
    for i, p in enumerate(provinces, 1):
        key = p["name"]
        if key in done and "error" not in done[key]:
            continue
        j = pvgis_optimal(p["lat"], p["lon"])
        if "error" in j:
            log(f"    [{i:02d}/{len(provinces)}] {key}: HATA {j['error']}")
            time.sleep(2.0)
            continue
        fx = j["inputs"]["mounting_system"]["fixed"]
        tot = j["outputs"]["totals"]["fixed"]
        done[key] = {
            "tilt_opt": fx["slope"]["value"],
            "azimuth_opt": fx["azimuth"]["value"],
            "E_y_kwh_per_kwp": tot["E_y"],
            "H_i_y_kwh_m2": tot["H(i)_y"],
            "monthly_E_m": [m["E_m"] for m in j["outputs"]["monthly"]["fixed"]],
            "monthly_H_m": [m["H(i)_m"] for m in j["outputs"]["monthly"]["fixed"]],
            "radiation_db": j["inputs"]["meteo_data"]["radiation_db"],
            "year_min": j["inputs"]["meteo_data"]["year_min"],
            "year_max": j["inputs"]["meteo_data"]["year_max"],
        }
        log(f"    [{i:02d}/{len(provinces)}] {key}: egim={done[key]['tilt_opt']} "
            f"azimut={done[key]['azimuth_opt']} E_y={done[key]['E_y_kwh_per_kwp']}")
        dest.write_text(json.dumps(done, ensure_ascii=False, indent=1), encoding="utf-8")
        time.sleep(0.7)   # API'ye saygili ol
    return done


# --------------------------------------------------------------------------
# 4) NASA POWER - saatlik gercek isinim (GHI/DNI/DHI) -> egim egrisi + tracker
#    Kamuya acik alan adi, anahtar yok.
# --------------------------------------------------------------------------
NASA = "https://power.larc.nasa.gov/api/temporal/hourly/point"
# Not: saatlik API'de difuz bilesen ALLSKY_SFC_SW_DIFF adiyla gecer (DHI degil)
NASA_PARAMS = "ALLSKY_SFC_SW_DWN,ALLSKY_SFC_SW_DNI,ALLSKY_SFC_SW_DIFF,T2M"

def fetch_nasa(provinces, outdir, year=2023):
    """Tum 81 il icin saatlik isinim. NASA POWER = kamuya acik, anahtar yok."""
    for i, p in enumerate(provinces, 1):
        key = _norm(p["name"])
        dest = outdir / f"nasa_{key}_{year}.json"
        if dest.exists() and dest.stat().st_size > 5000:
            continue
        params = {
            "parameters": NASA_PARAMS, "community": "RE",
            "longitude": round(p["lon"], 3), "latitude": round(p["lat"], 3),
            "start": f"{year}0101", "end": f"{year}1231",
            "format": "JSON",
        }
        for attempt in range(4):
            try:
                r = requests.get(NASA, params=params, headers=UA, timeout=TIMEOUT)
                if r.status_code == 200:
                    dest.write_bytes(r.content)
                    log(f"    [{i:02d}/81] NASA {p['name']} -> {dest.stat().st_size//1024} KB")
                    break
                log(f"    [{i:02d}/81] NASA {p['name']}: HATA {r.status_code}")
            except requests.RequestException as e:
                log(f"    [{i:02d}/81] NASA {p['name']}: {str(e)[:60]}")
            time.sleep(2 * (attempt + 1))
        time.sleep(1.0)


# --------------------------------------------------------------------------
def main():
    log("== 1. Kaggle ==")
    for name, ref in KAGGLE.items():
        try:
            download_kaggle(name, ref, RAW / "kaggle")
        except Exception as e:  # noqa: BLE001
            log(f"  [FAIL] {name}: {e}")

    log("== 2. GeoNames (81 il) ==")
    provinces = download_geonames()
    (RAW / "geo" / "provinces_geo.json").write_text(
        json.dumps(provinces, ensure_ascii=False, indent=1), encoding="utf-8")

    log("== 3. PVGIS optimum egim ==")
    fetch_pvgis_all(provinces, RAW / "pvgis")

    log("== 4. NASA POWER saatlik isinim ==")
    fetch_nasa(provinces, RAW / "nasa")

    log("BITTI.")


if __name__ == "__main__":
    sys.exit(main())
