"""index.html üretir: public/data/*.json verisini tools/index_template.html içine gömer.

Kullanım:  python tools/04_build_index.py
Sonuç:     index.html  (tarayıcıda doğrudan açılır, sunucu gerekmez)
"""

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "public" / "data"
TEMPLATE = ROOT / "tools" / "index_template.html"
OUT = ROOT / "index.html"
MARKER = "__APP_DATA__"


def load(name):
    with open(DATA / name, encoding="utf-8") as f:
        return json.load(f)


def main():
    provinces = load("provinces.json")["provinces"]
    validation = load("validation.json")
    national = load("national.json")

    slim = []
    for p in provinces:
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
        },
        "national": {
            "hours": national["hours"],
            "monthly_mwh": national["monthly_mwh"],
            "years": national["years"],
            "ptf_try_mwh_mean": national["ptf_try_mwh_mean"],
            "source": national["source"],
            "caveat": national["caveat"],
        },
        "provinces": slim,
    }

    blob = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    template = TEMPLATE.read_text(encoding="utf-8")
    if MARKER not in template:
        raise SystemExit("Şablon içinde %s işareti yok." % MARKER)
    html = template.replace(MARKER, blob)
    OUT.write_text(html, encoding="utf-8")
    print("yazıldı: %s (%.1f KB, %d il)" % (OUT.name, OUT.stat().st_size / 1024, len(slim)))


if __name__ == "__main__":
    main()
