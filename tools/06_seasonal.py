"""Aylık eğri üretir: her il için 12 ayın sabit / mevsimlik / en iyi eğim POA'sı.

Girdi : data/raw/nasa/*.json (saatlik GHI/DNI/DHI, 2023) + public/data/provinces.json
Cikti : tools/seasonal_monthly.json
         {"Ankara": {"fixed":[12], "seasonal":[12], "opt":[12], "opt_poa":[12]}}

04_build_index.py bu dosyayı index.html'e gömer. Model tools/solar.py ile aynıdır.

Calistir: python tools/06_seasonal.py
"""

import json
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
OUT = ROOT / "tools" / "seasonal_monthly.json"
DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
SUMMER = (4, 5, 6, 7, 8, 9)


def main():
    provs = json.loads((ROOT / "public" / "data" / "provinces.json").read_text(encoding="utf-8"))["provinces"]
    cum = np.cumsum([0] + DAYS)
    out = {}
    worst = 0.0
    for i, p in enumerate(provs, 1):
        f = RAW / "nasa" / ("nasa_%s_2023.json" % datasets.norm(p["name"]))
        if not f.exists():
            print("atlandi (veri yok): %s" % p["name"])
            continue
        d = datasets.load_nasa(f)
        zen, az = solar.solar_position_vec(p["lat"], p["lon"], d["doy"], d["hour_utc"])
        ghi, dni, dhi = d["ghi"], d["dni"], d["dhi"]
        month = np.clip(np.searchsorted(cum, d["doy"], side="right"), 1, 12)

        tilt_fixed = float(p["tilt_opt"])
        t_sum = float(p["systems"]["seasonal"]["tilt_summer"])
        t_win = float(p["systems"]["seasonal"]["tilt_winter"])
        poa_fixed = solar.poa_hay(ghi, dni, dhi, zen, az, np.radians(tilt_fixed), 0.0)

        fixed, seasonal, opt, opt_poa = [], [], [], []
        for m in range(1, 13):
            sel = month == m
            fixed.append(round(float(poa_fixed[sel].sum()) / 1000.0, 1))
            t_m = t_sum if m in SUMMER else t_win
            pm = solar.poa_hay(ghi[sel], dni[sel], dhi[sel], zen[sel], az[sel],
                               np.radians(t_m), 0.0)
            seasonal.append(round(float(pm.sum()) / 1000.0, 1))

            best, bt = -1.0, 0
            for t in range(0, 61):
                v = float(solar.poa_hay(ghi[sel], dni[sel], dhi[sel], zen[sel], az[sel],
                                        np.radians(t), 0.0).sum())
                if v > best:
                    best, bt = v, t
            opt.append(bt)
            opt_poa.append(round(best / 1000.0, 1))

        out[p["name"]] = {"fixed": fixed, "seasonal": seasonal, "opt": opt, "opt_poa": opt_poa}

        # capraz kontrol: ay toplamlari yillik sonucla uyusmali
        diff = max(abs(sum(fixed) - p["systems"]["fixed"]["poa"]),
                   abs(sum(seasonal) - p["systems"]["seasonal"]["poa"]))
        worst = max(worst, diff)
        print("[%02d/81] %-16s sabit=%5.0f mevsimlik=%5.0f fark=%.1f"
              % (i, p["name"], sum(fixed), sum(seasonal), diff))

    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("\nyazildi: %s (%.0f KB)  en buyuk capraz kontrol farki: %.1f kWh/m2"
          % (OUT.name, OUT.stat().st_size / 1024, worst))


if __name__ == "__main__":
    main()
