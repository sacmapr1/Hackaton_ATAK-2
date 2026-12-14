"""index.html üretir: tüm veriyi tools/index_template.html içine gömer.

Girdi : public/data/*.json · tools/seasonal_monthly.json · tools/turkey_outline.json
Cikti : index.html  (tarayıcıda doğrudan açılır, sunucu gerekmez)

Hazırlık sırası:
    python tools/05_map.py         # harita sınırı (bir kez)
    python tools/06_seasonal.py    # aylık eğriler (bir kez, ham NASA verisi gerekir)
    python tools/04_build_index.py
"""

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "public" / "data"
TOOLS = ROOT / "tools"
TEMPLATE = TOOLS / "index_template.html"
SEASONAL = TOOLS / "seasonal_monthly.json"
MAP = TOOLS / "turkey_outline.json"
CSV_FACTS = TOOLS / "csv_facts.json"
QA_MODEL = TOOLS / "qa_model.json"
OUT = ROOT / "index.html"
MARKER = "__APP_DATA__"


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main():
    provinces = load(DATA / "provinces.json")["provinces"]
    validation = load(DATA / "validation.json")
    national = load(DATA / "national.json")
    seasonal = load(SEASONAL) if SEASONAL.exists() else {}
    outline = load(MAP) if MAP.exists() else None
    csv_facts = load(CSV_FACTS) if CSV_FACTS.exists() else {}
    qa_model = load(QA_MODEL) if QA_MODEL.exists() else None

    coords = {}
    if outline:
        pr = outline["proj"]
        for p in provinces:
            x = pr["pad"] + (p["lon"] - pr["lon_min"]) * pr["coslat"] * pr["scale"]
            y = pr["pad"] + (pr["lat_max"] - p["lat"]) * pr["scale"]
            coords[p["name"]] = [round(x, 1), round(y, 1)]

    slim = []
    for p in provinces:
        s = seasonal.get(p["name"], {})
        prof = p.get("profile") or []
        flat = [int(round(v)) for m in prof for h in m for v in h]
        slim.append({
            "plate": p["plate"],
            "name": p["name"],
            "lat": round(p["lat"], 4),
            "lon": round(p["lon"], 4),
            "ghi_y": p["ghi_y"],
            "dni_y": p["dni_y"],
            "t2m_mean": p["t2m_mean"],
            "tilt_opt": p["tilt_opt"],
            "azimuth_opt": p["azimuth_opt"],
            "pvgis_tilt": p["pvgis_tilt"],
            "pvgis_ey_kwh_kwp": round(p["pvgis_ey_kwh_kwp"], 1),
            "systems": {
                "fixed": {"poa": round(p["systems"]["fixed"]["poa"], 1),
                          "tilt": p["systems"]["fixed"]["tilt"],
                          "azimuth": p["systems"]["fixed"]["azimuth"]},
                "seasonal": {"poa": round(p["systems"]["seasonal"]["poa"], 1),
                             "tilt_summer": p["systems"]["seasonal"]["tilt_summer"],
                             "tilt_winter": p["systems"]["seasonal"]["tilt_winter"]},
                "single_axis": {"poa": round(p["systems"]["single_axis"]["poa"], 1)},
                "vertical_axis": {"poa": round(p["systems"]["vertical_axis"]["poa"], 1)},
                "dual_axis": {"poa": round(p["systems"]["dual_axis"]["poa"], 1)},
            },
            "monthly": {
                "fixed": [round(v, 1) for v in p["monthly"]["fixed"]],
                "single_axis": [round(v, 1) for v in p["monthly"]["single_axis"]],
            },
            "seasonal": s,
            "profile": flat,
            "xy": coords.get(p["name"]),
        })

    payload = {
        "generated": "2026-12-14",
        "validation": {
            "n": validation["n"],
            "tilt_abs_mean": validation["tilt_abs_mean"],
            "tilt_exact_within_2deg": validation["tilt_exact_within_2deg"],
            "poa_abs_mean_pct": validation["poa_abs_mean_pct"],
            "poa_abs_median_pct": validation["poa_abs_median_pct"],
            "poa_within_5pct": validation["poa_within_5pct"],
            "rows": validation["rows"],
        },
        "national": {
            "hours": national["hours"],
            "monthly_mwh": national["monthly_mwh"],
            "years": national["years"],
            "ptf_try_mwh_mean": national["ptf_try_mwh_mean"],
            "source": national["source"],
            "caveat": national["caveat"],
        },
        "map": {
            "w": outline["w"] if outline else 1000,
            "h": outline["h"] if outline else 438,
            "path": outline["path"] if outline else "",
            "source": outline["source"] if outline else "",
        },
        "provinces": slim,
        "csvFacts": csv_facts,
        "model": qa_model,
    }

    blob = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    template = TEMPLATE.read_text(encoding="utf-8")
    if MARKER not in template:
        raise SystemExit("Şablon içinde %s işareti yok." % MARKER)
    html = template.replace(MARKER, blob)
    OUT.write_text(html, encoding="utf-8")
    print("yazıldı: %s (%.0f KB, %d il, mevsimlik: %s, harita: %s, csv özeti: %d, model: %s)"
          % (OUT.name, OUT.stat().st_size / 1024, len(slim),
             "var" if seasonal else "YOK", "var" if outline else "YOK",
             len(csv_facts), ("%d niyet / %%%.1f doğruluk" % (len(qa_model["intents"]), qa_model["accuracy"] * 100)) if qa_model else "YOK"))


if __name__ == "__main__":
    main()
