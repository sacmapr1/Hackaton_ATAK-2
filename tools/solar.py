"""
Gunes geometrisi ve duzlem-isi (plane-of-array) modeli.

Bu modul hem dogrulama (PVGIS ile karsilastirma) hem de uygulamaya
gidecek veriyi uretmek icin kullanilir. TypeScript tarafindaki
src/lib/solar.ts ile AYNI formulleri icerir; bu yuzden buradaki
dogrulama, uygulamanin da dogru oldugunu gosterir.
"""

import math

import numpy as np

DEG = math.pi / 180.0


# ---------------------------------------------------------------- gunes konumu
def solar_position(lat_deg, lon_deg, doy, hour_utc):
    """NOAA yaklasimi. lat: enlem (+K), lon: boylam (+D), doy: yil icinde
    gun (1-366), hour_utc: UTC saat (0-23, ondalik olabilir).

    UTC kullandigimiz icin saat dilimi terimi sifirdir; boylam terimi kalir.

    Donus: (zenit_rad, azimut_rad)  azimut: 0=Guney, + bati, - dogu
    """
    lat = lat_deg * DEG
    g = 2.0 * math.pi / 365.0 * (doy - 1 + (hour_utc - 12.0) / 24.0)

    eqtime = 229.18 * (0.000075
                       + 0.001868 * math.cos(g) - 0.032077 * math.sin(g)
                       - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
    decl = (0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g)
            - 0.006758 * math.cos(2 * g) + 0.000907 * math.sin(2 * g)
            - 0.002697 * math.cos(3 * g) + 0.001480 * math.sin(3 * g))

    tst = hour_utc * 60.0 + eqtime + 4.0 * lon_deg     # UTC => tz terimi 0
    ha = (tst / 4.0 - 180.0) * DEG

    cosz = (math.sin(lat) * math.sin(decl)
            + math.cos(lat) * math.cos(decl) * math.cos(ha))
    cosz = max(-1.0, min(1.0, cosz))
    zen = math.acos(cosz)

    # azimut: kuzeyden saat yonunde
    den = math.cos(lat) * math.sin(zen)
    if abs(den) < 1e-9:
        az_n = 0.0
    else:
        c = (math.sin(decl) - math.sin(lat) * cosz) / den
        c = max(-1.0, min(1.0, c))
        az_n = math.acos(c)
        if ha > 0:
            az_n = 2 * math.pi - az_n
    return zen, az_n - math.pi          # guneye gore, + bati


def solar_position_vec(lat_deg, lon_deg, doy, hour_utc):
    """Vektorize surum: doy ve hour_utc numpy dizileri."""
    lat = np.radians(lat_deg)
    g = 2.0 * np.pi / 365.0 * (doy - 1 + (hour_utc - 12.0) / 24.0)

    eqtime = 229.18 * (0.000075
                       + 0.001868 * np.cos(g) - 0.032077 * np.sin(g)
                       - 0.014615 * np.cos(2 * g) - 0.040849 * np.sin(2 * g))
    decl = (0.006918 - 0.399912 * np.cos(g) + 0.070257 * np.sin(g)
            - 0.006758 * np.cos(2 * g) + 0.000907 * np.sin(2 * g)
            - 0.002697 * np.cos(3 * g) + 0.001480 * np.sin(3 * g))

    ha = np.radians((hour_utc * 60.0 + eqtime + 4.0 * lon_deg) / 4.0 - 180.0)
    cosz = (np.sin(lat) * np.sin(decl)
            + np.cos(lat) * np.cos(decl) * np.cos(ha))
    cosz = np.clip(cosz, -1.0, 1.0)
    zen = np.arccos(cosz)

    den = np.cos(lat) * np.sin(zen)
    with np.errstate(divide="ignore", invalid="ignore"):
        c = (np.sin(decl) - np.sin(lat) * cosz) / den
    c = np.clip(np.nan_to_num(c, nan=0.0), -1.0, 1.0)
    az_n = np.arccos(c)
    az_n = np.where(ha > 0, 2 * np.pi - az_n, az_n)
    return zen, az_n - np.pi


# ------------------------------------------------------- duzlem isinimi (POA)
def cos_incidence(zen, az_south, tilt, azimuth):
    """Egik duzleme gelis acisinin kosinusu. tilt/azimuth radyan,
    azimuth 0=Guney."""
    return (np.cos(zen) * np.cos(tilt)
            + np.sin(zen) * np.sin(tilt) * np.cos(az_south - azimuth))


def poa_isotropic(ghi, dni, dhi, zen, az_south, tilt, azimuth, albedo=0.20):
    """Izotropik gokyuzu modeli. Duzlem isinimi (W/m2)."""
    ci = cos_incidence(zen, az_south, tilt, azimuth)
    beam = dni * np.maximum(0.0, ci)
    diff = dhi * (1.0 + np.cos(tilt)) / 2.0
    refl = ghi * albedo * (1.0 - np.cos(tilt)) / 2.0
    return beam + diff + refl


def poa_hay(ghi, dni, dhi, zen, az_south, tilt, azimuth, albedo=0.20, rb_max=3.5):
    """Hay-Davies anizotropik model.

    Standart bicim:
        A_i  = I_b / I_0            (anizotropi indeksi, I_0 = 1367 W/m2)
        R_b  = cos(theta_i) / cos(theta_z)
        D_c  = DHI * [ A_i*R_b + (1-A_i)*(1+cos b)/2 ]

    Not: R_b ustten sinirlanir. Sinirlamazsak gunes ufka yakinken
    (cos theta_z -> 0) difuz terim patlar ve fiziksel olmayan (>2x)
    sonuclar cikar; ilk surumde tam olarak bu hata vardi.
    """
    ci = np.maximum(0.0, cos_incidence(zen, az_south, tilt, azimuth))
    cosz = np.maximum(0.05, np.cos(zen))          # ufka yakin payda korumasi

    ai = np.clip(dni / 1367.0, 0.0, 1.0)          # anizotropi indeksi
    rb = np.clip(ci / cosz, 0.0, rb_max)          # beam egim faktoru

    beam = dni * ci
    diff = dhi * (ai * rb + (1.0 - ai) * (1.0 + np.cos(tilt)) / 2.0)
    refl = ghi * albedo * (1.0 - np.cos(tilt)) / 2.0
    return beam + diff + refl


# ------------------------------------------------------------- tracker tipleri
def single_axis_horizontal_ns(zen, az_south, ghi, dni, dhi,
                             albedo=0.20, n_angles=181):
    """Kuzey-guney yatay eksenli tek eksenli tracker (en yaygin tip).

    Her saat icin donme acisini sayisal olarak maksimize eder.
    """
    rots = np.linspace(-np.pi / 2, np.pi / 2, n_angles)
    best = np.zeros_like(ghi)
    for r in rots:
        # donme acisi r -> duzlem egimi |r|, azimutu +-90 (guneye gore)
        tilt = np.abs(r)
        azim = np.where(r >= 0, np.pi / 2, -np.pi / 2)
        val = poa_hay(ghi, dni, dhi, zen, az_south, tilt, azim, albedo)
        best = np.maximum(best, val)
    return best


def single_axis_vertical(zen, az_south, ghi, dni, dhi, tilt_opt,
                         albedo=0.20):
    """Dusey eksenli (azimut takipli) tracker: egim sabit, azimut gunesi izler."""
    return poa_hay(ghi, dni, dhi, zen, az_south,
                   np.full_like(zen, tilt_opt), az_south, albedo)


def dual_axis(zen, az_south, ghi, dni, dhi, albedo=0.20):
    """Cift eksenli: panel normali dogrudan gunese bakar."""
    beam = dni                                  # cos(theta_i) = 1
    diff = dhi * (1.0 + np.cos(zen)) / 2.0
    refl = ghi * albedo * (1.0 - np.cos(zen)) / 2.0
    return beam + diff + refl


# ------------------------------------------------------------ basit PV modeli
def pv_kwh_per_kwp(poa_wm2_monthly_hours):
    """Basit performans orani (PR) modeli. Girdi: saatlik POA dizisi (W/m2)."""
    return float(np.asarray(poa_wm2_monthly_hours).sum()) / 1000.0
