"""
Adim 2 - Model dogrulama.

Kendi duzlem-isinimi (POA) modelimizi, tamamen bagimsiz bir kaynak olan
PVGIS-SARAH2 uydu verisiyle karsilastirir. Amac: "bizim hesap dogru mu?"
sorusuna juri onunde sayiyla cevap verebilmek.

Calistir: python tools/02_validate.py
"""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import datasets  # noqa: E402
import solar  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"


def main():
    geo = datasets.load_json(RAW / "geo" / "provinces_geo.json")
    pvgis = datasets.load_json(RAW / "pvgis" / "provinces_optimal.json")

    tests = ["İstanbul", "Ankara", "Antalya", "Trabzon", "Erzurum", "Muğla"]
    print(f"{'il':<14}{'PVGIS_H(i)':>11}{'izotropik':>11}{'Hay':>9}"
          f"{'sapma_Hay':>11}{'NASA_GHI':>10}")
    print("-" * 68)

    errs_iso, errs_hay, tilt_diffs = [], [], []
    rows = []
    for p in geo:
        if p["name"] not in tests or p["name"] not in pvgis:
            continue
        f = RAW / "nasa" / f"nasa_{datasets.norm(p['name'])}_2023.json"
        if not f.exists():
            continue
        d = datasets.load_nasa(f)
        zen, az = solar.solar_position_vec(p["lat"], p["lon"], d["doy"], d["hour_utc"])

        opt = pvgis[p["name"]]
        tilt = np.radians(opt["tilt_opt"])
        azim = np.radians(opt["azimuth_opt"])

        poa_i = solar.poa_isotropic(d["ghi"], d["dni"], d["dhi"], zen, az, tilt, azim)
        poa_h = solar.poa_hay(d["ghi"], d["dni"], d["dhi"], zen, az, tilt, azim)

        hi, ii, ref = float(poa_h.sum()) / 1e3, float(poa_i.sum()) / 1e3, opt["H_i_y_kwh_m2"]
        e_hay = (hi - ref) / ref * 100.0
        errs_hay.append(abs(e_hay))
        errs_iso.append(abs((ii - ref) / ref * 100.0))
        print(f"{p['name']:<14}{ref:>11.0f}{ii:>11.0f}{hi:>9.0f}"
              f"{e_hay:>10.1f}%{float(d['ghi'].sum()) / 1e3:>10.0f}")

        # kendi optimum egimimiz
        best, best_t = -1.0, 0
        for t in range(0, 91, 1):
            s = float(solar.poa_hay(d["ghi"], d["dni"], d["dhi"], zen, az,
                                    np.radians(t), 0.0).sum())
            if s > best:
                best, best_t = s, t
        tilt_diffs.append(best_t - opt["tilt_opt"])
        rows.append((p["name"], best_t, opt["tilt_opt"]))

    print("-" * 68)
    print(f"Ortalama mutlak sapma  izotropik: {np.mean(errs_iso):.1f}%   "
          f"Hay-Davies: {np.mean(errs_hay):.1f}%")

    print("\nKendi optimum egimimiz vs PVGIS:")
    print(f"{'il':<14}{'bizim':>8}{'PVGIS':>8}{'fark':>7}")
    for name, mine, pv in rows:
        print(f"{name:<14}{mine:>8}{pv:>8}{mine - pv:>7}")
    print(f"ortalama fark: {np.mean(tilt_diffs):+.1f} derece "
          f"(|fark| {np.mean(np.abs(tilt_diffs)):.1f})")


if __name__ == "__main__":
    main()
