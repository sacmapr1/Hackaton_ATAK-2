"""Türkiye sınırını SVG yoluna çevirir (harita arka planı için).

Kaynak: Natural Earth 1:50m admin-0 ülke sınırları (kamu malı / public domain).
URL: https://github.com/nvkelso/natural-earth-vector (geojson/ne_50m_admin_0_countries.geojson)

Kullanım:
    curl -sL "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson" -o "$TEMP/ne50.geojson"
    python tools/05_map.py

Çıktı: tools/turkey_outline.json  {"w","h","path","proj":{lon_min,lat_min,coslat}}
04_build_index.py bu dosyayı index.html'e gömer.
"""

import json
import math
import os
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "turkey_outline.json"
SRC = pathlib.Path(os.environ.get("TEMP", "/tmp")) / "ne50.geojson"

W = 1000.0  # SVG genişliği
PAD = 8.0


def simplify(pts, eps):
    """Douglas-Peucker sadeleştirme."""
    if len(pts) < 3:
        return pts
    x1, y1 = pts[0]
    x2, y2 = pts[-1]
    idx, dmax = -1, 0.0
    dx, dy = x2 - x1, y2 - y1
    norm = math.hypot(dx, dy) or 1e-12
    for i in range(1, len(pts) - 1):
        x0, y0 = pts[i]
        d = abs(dy * x0 - dx * y0 + x2 * y1 - y2 * x1) / norm
        if d > dmax:
            idx, dmax = i, d
    if dmax > eps:
        left = simplify(pts[: idx + 1], eps)
        right = simplify(pts[idx:], eps)
        return left[:-1] + right
    return [pts[0], pts[-1]]


def main():
    if not SRC.exists():
        raise SystemExit("Kaynak yok: %s (yukarıdaki curl komutunu çalıştır)" % SRC)
    with open(SRC, encoding="utf-8") as f:
        geo = json.load(f)
    feat = next(
        (f for f in geo["features"]
         if f["properties"].get("ADMIN") == "Turkey" or f["properties"].get("NAME") == "Turkey"),
        None,
    )
    if feat is None:
        raise SystemExit("Türkiye kaydı bulunamadı.")

    geom = feat["geometry"]
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]

    # ana kara + büyük adalar (alanı çok küçük parçaları at)
    rings = []
    for poly in polys:
        ring = poly[0]
        if len(ring) < 4:
            continue
        area = 0.0
        for i in range(len(ring) - 1):
            area += ring[i][0] * ring[i + 1][1] - ring[i + 1][0] * ring[i][1]
        rings.append((abs(area), ring))
    rings.sort(reverse=True)
    keep = [r for a, r in rings if a >= rings[0][0] * 0.004]

    lons = [p[0] for r in keep for p in r]
    lats = [p[1] for r in keep for p in r]
    lon_min, lon_max = min(lons), max(lons)
    lat_min, lat_max = min(lats), max(lats)
    coslat = math.cos(math.radians((lat_min + lat_max) / 2.0))

    span_x = (lon_max - lon_min) * coslat
    span_y = lat_max - lat_min
    scale = (W - 2 * PAD) / span_x
    H = round(span_y * scale + 2 * PAD, 1)

    def project(lon, lat):
        x = PAD + (lon - lon_min) * coslat * scale
        y = PAD + (lat_max - lat) * scale
        return round(x, 1), round(y, 1)

    d = []
    for ring in keep:
        # kapalı halkada ilk ve son nokta aynıdır; sadeleştirme için sonuncuyu at
        coords = ring[:-1] if len(ring) > 1 and ring[0][:2] == ring[-1][:2] else ring
        pts = [project(lon, lat) for lon, lat in coords]
        pts = simplify(pts, 0.5)
        d.append("M" + " L".join("%g %g" % p for p in pts) + " Z")

    out = {
        "w": W,
        "h": H,
        "path": " ".join(d),
        "proj": {"lon_min": lon_min, "lat_max": lat_max, "coslat": coslat, "scale": scale, "pad": PAD},
        "source": "Natural Earth 1:50m admin-0 (public domain)",
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("yazıldı: %s  viewBox=0 0 %g %g  path=%d bayt" % (OUT.name, W, H, len(out["path"])))


if __name__ == "__main__":
    main()
