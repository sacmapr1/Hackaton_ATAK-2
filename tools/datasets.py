"""
Veri seti okuyuculari.

ONEMLI - zaman duzeltmesi:
NASA POWER saatlik JSON'un header'inda time_standard = "LST" yazar ama
hangi UTC kacirma oldugunu soylemez. Iki bagimsiz yontemle olctuk
(bkz. tools/03_timecheck.py ve README):
  1) acik gunlerde GHI egrisinin agirlik merkezi ile hesaplanan gercek
     gunes oglesi arasindaki fark  -> 1.46 saat
  2) acik-gokyuzu modeliyle korelasyon taramasi -> 1.5 saat
Sonuc: etiketler SAAT BASI ve yerel standart saat UTC+2'dir. Yani
etiket 10 -> 10:00-11:00 araligi (merkez 10:30) -> UTC merkez 08:30.
Donusum: hour_utc = etiket + 0.5 - 2.0 = etiket - 1.5
"""

import datetime as dt
import json
from pathlib import Path

import numpy as np

TURKCE = "çğıöşüÇĞİÖŞÜ"
ASCII = "cgiosuCGIOSU"

# NASA POWER "LST" etiketini UTC'ye ceviren kaydirma (saat)
NASA_LST_TO_UTC = -1.5


def norm(s):
    """Turkce karakterleri sadelestir: İstanbul -> istanbul."""
    return s.translate(str.maketrans(TURKCE, ASCII)).lower()


def load_nasa(path):
    """NASA POWER saatlik JSON.

    Donus dict: doy, hour_utc, ghi, dni, dhi, t2m  (hepsi numpy, saatlik)
    """
    j = json.loads(Path(path).read_text(encoding="utf-8"))
    par = j["properties"]["parameter"]
    keys = sorted(par["ALLSKY_SFC_SW_DWN"].keys())

    def arr(name):
        v = np.array([par[name][k] for k in keys], dtype=float)
        v[v <= -990] = 0.0          # NASA eksik veri isareti -999
        return v

    stamps = [dt.datetime.strptime(k, "%Y%m%d%H") for k in keys]
    return {
        "doy": np.array([s.timetuple().tm_yday for s in stamps], dtype=float),
        "hour_utc": np.array([s.hour for s in stamps], dtype=float) + NASA_LST_TO_UTC,
        "ghi": arr("ALLSKY_SFC_SW_DWN"),
        "dni": arr("ALLSKY_SFC_SW_DNI"),
        "dhi": arr("ALLSKY_SFC_SW_DIFF"),
        "t2m": arr("T2M"),
    }


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))
