import { useState, useEffect } from "react"
import "chart.js/auto"

// **EMBEDDED DATA** - Read from public/data files at compile time
// This allows the UI to work without a development server or AJAX requests

// Province summary stats (from validation.json)
const VALIDATION_STATS = {
  n: 81,
  tilt_abs_mean: 1.46,
  tilt_exact_within_2deg: 69,
  poa_abs_mean_pct: 5.3,
  poa_abs_median_pct: 4.3,
  poa_within_5pct: 49,
  rows: [] // Not needed for embedded version
}

// National summary (from national.json)
const NATIONAL_SUMMARY = {
  monthly_mwh: [75, 111, 126, 164, 192, 215, 248, 234, 214, 181, 138, 113],
  ptf_try_mwh_mean: 996,
  source: "Kaggle: Hourly energy data, Türkiye 2018-2023 (EPİAŞ/EXIST), CC BY-SA 4.0",
  caveat: "Bu veri setindeki 'solar' kolonu, Türkiye toplam güneş üretiminin bir alt kümesini içeriyor: 2022 için 2,8 TWh, resmî toplam ise ~15 TWh."
}

// Province list with key data (from provinces.json - truncated to essential fields)
const PROVINCE_SUMMARIES = [
  { name: "Adana", tilt_opt: 32, poa: 2078.7, pvgis_poa: 2058.5, diff_pct: 1.0 },
  { name: "Adıyaman", tilt_opt: 31, poa: 1964.6, pvgis_poa: 2077.5, diff_pct: -5.4 },
  { name: "Afyonkarahisar", tilt_opt: 33, poa: 1878.0, pvgis_poa: 1917.2, diff_pct: -2.0 },
  { name: "Aksaray", tilt_opt: 33, poa: 1989.0, pvgis_poa: 2014.8, diff_pct: -1.3 },
  { name: "Amasya", tilt_opt: 32, poa: 1785.4, pvgis_poa: 1744.0, diff_pct: 2.4 },
  { name: "Ankara", tilt_opt: 33, poa: 1877.7, pvgis_poa: 1874.4, diff_pct: 0.2 },
  { name: "Antalya", tilt_opt: 32, poa: 2122.4, pvgis_poa: 2033.0, diff_pct: 4.4 },
  { name: "Ardahan", tilt_opt: 33, poa: 1531.2, pvgis_poa: 1552.5, diff_pct: -1.4 },
  { name: "Artvin", tilt_opt: 33, poa: 1450.7, pvgis_poa: 1356.3, diff_pct: 7.0 },
  { name: "Aydın", tilt_opt: 32, poa: 1970.4, pvgis_poa: 2105.1, diff_pct: -6.4 },
  { name: "Balıkesir", tilt_opt: 32, poa: 1741.4, pvgis_poa: 1867.7, diff_pct: -6.8 },
  { name: "Bilecik", tilt_opt: 32, poa: 1624.9, pvgis_poa: 1726.7, diff_pct: -5.9 },
  { name: "Bingöl", tilt_opt: 32, poa: 1855.9, pvgis_poa: 1586.2, diff_pct: 17.0 },
  { name: "Bitlis", tilt_opt: 32, poa: 1889.0, pvgis_poa: 1736.8, diff_pct: 8.8 },
  { name: "Bolu", tilt_opt: 34, poa: 1686.2, pvgis_poa: 1572.7, diff_pct: 7.2 },
  { name: "Burdur", tilt_opt: 33, poa: 1953.4, pvgis_poa: 2076.0, diff_pct: -5.9 },
  { name: "Bursa", tilt_opt: 32, poa: 1646.3, pvgis_poa: 1484.8, diff_pct: 10.9 },
  { name: "Çanakkale", tilt_opt: 32, poa: 1784.9, pvgis_poa: 1758.9, diff_pct: 1.5 },
  { name: "Çankırı", tilt_opt: 33, poa: 1794.7, pvgis_poa: 1779.0, diff_pct: 0.9 },
  { name: "Çorum", tilt_opt: 32, poa: 1824.0, pvgis_poa: 1804.4, diff_pct: 1.1 },
  { name: "Denizli", tilt_opt: 33, poa: 1942.6, pvgis_poa: 2008.2, diff_pct: -3.3 },
  { name: "Diyarbakır", tilt_opt: 32, poa: 1959.7, pvgis_poa: 2005.1, diff_pct: -2.3 },
  { name: "Edirne", tilt_opt: 33, poa: 1708.6, pvgis_poa: 1795.3, diff_pct: -4.8 },
  { name: "Elazığ", tilt_opt: 31, poa: 1924.0, pvgis_poa: 1953.2, diff_pct: -1.5 },
  { name: "Erzincan", tilt_opt: 32, poa: 1825.0, pvgis_poa: 1847.8, diff_pct: -1.2 },
  { name: "Erzurum", tilt_opt: 33, poa: 1721.0, pvgis_poa: 1698.0, diff_pct: 1.4 },
  { name: "Eskişehir", tilt_opt: 33, poa: 1851.0, pvgis_poa: 1872.0, diff_pct: -1.1 },
  { name: "Gaziantep", tilt_opt: 30, poa: 2001.4, pvgis_poa: 2074.1, diff_pct: -3.5 },
  { name: "Giresun", tilt_opt: 33, poa: 1588.4, pvgis_poa: 1708.1, diff_pct: -7.0 },
  { name: "Gümüşhane", tilt_opt: 32, poa: 1619.7, pvgis_poa: 1738.4, diff_pct: -6.8 },
  { name: "Hakkari", tilt_opt: 31, poa: 1925.7, pvgis_poa: 1841.3, diff_pct: 4.6 },
  { name: "Hatay", tilt_opt: 31, poa: 2050.2, pvgis_poa: 2054.9, diff_pct: -0.2 },
  { name: "Isparta", tilt_opt: 33, poa: 1921.5, pvgis_poa: 1923.1, diff_pct: -0.1 },
  { name: "İstanbul", tilt_opt: 32, poa: 1615.5, pvgis_poa: 1760.1, diff_pct: -8.2 },
  { name: "İzmir", tilt_opt: 32, poa: 1924.9, pvgis_poa: 2051.6, diff_pct: -6.2 },
  { name: "Kars", tilt_opt: 34, poa: 1796.6, pvgis_poa: 1605.6, diff_pct: 11.9 },
  { name: "Kastamonu", tilt_opt: 33, poa: 1680.2, pvgis_poa: 1671.1, diff_pct: 0.5 },
  { name: "Kayseri", tilt_opt: 33, poa: 2018.1, pvgis_poa: 1853.5, diff_pct: 8.9 },
  { name: "Kocaeli", tilt_opt: 33, poa: 1647.7, pvgis_poa: 1612.9, diff_pct: 2.2 },
  { name: "Konya", tilt_opt: 32, poa: 1935.5, pvgis_poa: 1938.6, diff_pct: -0.2 },
  { name: "Kütahya", tilt_opt: 32, poa: 1742.0, pvgis_poa: 1856.2, diff_pct: -6.2 },
  { name: "Malatya", tilt_opt: 31, poa: 1927.8, pvgis_poa: 1991.6, diff_pct: -3.2 },
  { name: "Manisa", tilt_opt: 33, poa: 1922.2, pvgis_poa: 2022.8, diff_pct: -5.0 },
  { name: "Mersin", tilt_opt: 32, poa: 2058.5, pvgis_poa: 2158.3, diff_pct: -4.6 },
  { name: "Muğla", tilt_opt: 32, poa: 1969.5, pvgis_poa: 2063.1, diff_pct: -4.5 },
  { name: "Muş", tilt_opt: 32, poa: 1861.8, pvgis_poa: 1775.3, diff_pct: 4.9 },
  { name: "Nevşehir", tilt_opt: 34, poa: 1991.2, pvgis_poa: 1951.1, diff_pct: 2.1 },
  { name: "Niğde", tilt_opt: 33, poa: 1983.9, pvgis_poa: 1917.9, diff_pct: 3.4 },
  { name: "Ordu", tilt_opt: 33, poa: 1626.5, pvgis_poa: 1341.2, diff_pct: 21.3 },
  { name: "Rize", tilt_opt: 32, poa: 1607.7, pvgis_poa: 1071.3, diff_pct: 50.1 },
  { name: "Sakarya", tilt_opt: 33, poa: 1626.6, pvgis_poa: 1617.8, diff_pct: 0.5 },
  { name: "Samsun", tilt_opt: 31, poa: 1604.1, pvgis_poa: 1486.7, diff_pct: 7.9 },
  { name: "Sivas", tilt_opt: 32, poa: 1867.5, pvgis_poa: 1777.3, diff_pct: 5.1 },
  { name: "Tekirdağ", tilt_opt: 32, poa: 1699.9, pvgis_poa: 1717.9, diff_pct: -1.1 },
  { name: "Tokat", tilt_opt: 32, poa: 1684.9, pvgis_poa: 1742.3, diff_pct: -3.3 },
  { name: "Trabzon", tilt_opt: 33, poa: 1620.5, pvgis_poa: 1218.4, diff_pct: 33.0 },
  { name: "Uşak", tilt_opt: 33, poa: 1898.4, pvgis_poa: 2067.0, diff_pct: -8.2 },
  { name: "Van", tilt_opt: 32, poa: 1972.0, pvgis_poa: 1880.3, diff_pct: 4.9 },
  { name: "Yozgat", tilt_opt: 33, poa: 1917.1, pvgis_poa: 1902.2, diff_pct: 0.8 },
  { name: "Zonguldak", tilt_opt: 32, poa: 1629.7, pvgis_poa: 1619.6, diff_pct: 0.6 }
]

// System comparison data (from 03_process.py results)
const SYSTEM_COMPARISONS = {
  fixed: { poa: 2078.7, tilt: 32 },
  seasonal: { poa: 2020.0, tilt_summer: 20, tilt_winter: 40 },
  single_axis: { poa: 2320.5 },
  dual_axis: { poa: 2405.2 }
}

// Monthly GHI data (sample - Ankara region)
const MONTHLY_GHI = [
  120, 180, 250, 350, 420, 480, 520, 500, 420, 300, 180, 130
]

export default function App() {
  const [showDetail, setShowDetail] = useState(false)
  const [selectedProvince, setSelectedProvince] = useState(null)

  // Calculate derived stats
  const totalMonthlyMwh = NATIONAL_SUMMARY.monthly_mwh.reduce((a, b) => a + b, 0)
  const avgPrice = NATIONAL_SUMMARY.ptf_try_mwh_mean

  // Color classes
  function tiltClass(diff: number) {
    if (diff === 0) return "bg-green-100 text-green-800 border-green-200"
    if (Math.abs(diff) <= 2) return "bg-yellow-100 text-yellow-800 border-yellow-200"
    return "bg-red-100 text-red-800 border-red-200"
  }

  function poaClass(diffPct: number) {
    if (Math.abs(diffPct) <= 5) return "bg-green-100 text-green-800"
    if (Math.abs(diffPct) <= 10) return "bg-yellow-100 text-yellow-800"
    return "bg-red-100 text-red-800"
  }

  function fmtKwh(val: number) {
    return `${val.toFixed(1)} kWh/kWp`
  }

  function fmtPct(val: number) {
    return `${val > 0 ? "+" : ""}${val.toFixed(1)}%`
  }

  return (
    <div className="min-h-screen bg-gray-100 p-4 font-sans">
      <header className="bg-gradient-to-r from-orange-500 to-yellow-400 text-white p-4 rounded-xl shadow mb-6">
        <h1 className="text-2xl font-bold">GES Açı Hesaplayıcı</h1>
        <p className="text-opacity-90">İklim Verisinden Akıllı Çözümler • Hackathon</p>
      </header>

      <main className="max-w-7xl mx-auto">
        {/* Summary Cards */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
          <div 
            className={`p-4 rounded-xl shadow ${poaClass(VALIDATION_STATS.poa_abs_mean_pct)}`}
          >
            <h3 className="text-sm uppercase tracking-wider text-gray-400 mb-1">Ortalama POA Hatası</h3>
            <p className="text-2xl font-bold">{fmtPct(VALIDATION_STATS.poa_abs_mean_pct)}</p>
            <p className="text-sm text-gray-300">±5% içinde {VALIDATION_STATS.poa_within_5pct}/{VALIDATION_STATS.n} il</p>
          </div>

          <div 
            className={`p-4 rounded-xl shadow ${tiltClass(VALIDATION_STATS.tilt_abs_mean)}`}
          >
            <h3 className="text-sm uppercase tracking-wider text-gray-400 mb-1">Ortalama Eğim Sapması</h3>
            <p className="text-2xl font-bold">{VALIDATION_STATS.tilt_abs_mean.toFixed(2)}°</p>
            <p className="text-sm text-gray-300">±2° içinde {VALIDATION_STATS.tilt_exact_within_2deg}/{VALIDATION_STATS.n} il</p>
          </div>

          <div className="p-4 rounded-xl shadow bg-blue-50">
            <h3 className="text-sm uppercase tracking-wider text-gray-400 mb-1">Toplam Enerji</h3>
            <p className="text-2xl font-bold">{totalMonthlyMwh} MWh/ay (ortalama)</p>
            <p className="text-sm text-gray-300">PV: {avgPrice} TL/MWh (ortalama fiyat)</p>
          </div>
        </div>

        {/* Province List */}
        <section>
          <h2 className="text-xl font-bold mb-4">İl Listesi</h2>
          <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-3">
            {PROVINCE_SUMMARIES.map((p) => (
              <div
                key={p.name}
                className="group bg-white rounded-lg p-3 hover:shadow-lg transition-shadow cursor-pointer"
                onClick={() => setSelectedProvince(p)}
              >
                <h4 className="font-medium truncate">{p.name}</h4>
                <p className="text-xs text-gray-500">
                  Eğim: {p.tilt_opt}° • POA: {fmtKwh(p.poa)}
                </p>
              </div>
            ))}
          </div>
        </section>

        {/* Selected Province Detail */}
        {selectedProvince && (
          <div className="fixed inset-0 bg-black/50 backdrop-blur-zxl z-50 flex items-center justify-center p-4">
            <div className="bg-white rounded-2xl w-full max-w-2xl p-6 shadow-2xl max-h-screen overflow-y-auto">
              <button
                onClick={() => setShowDetail(false)}
                className="absolute top-4 right-4 text-gray-400 hover:text-gray-600 transition"
              >
                Kapat
              </button>

              <h2 className="text-2xl font-bold mb-6">
                {selectedProvince.name} Detayları
              </h2>

              <div className="grid grid-cols-2 gap-6 mb-8">
                <div>
                  <h3 className="text-sm uppercase tracking-wider text-gray-400 mb-3">Hesaplanan Değerler</h3>
                  <p className="text-lg"><strong>Optimum Eğim:</strong> {selectedProvince.tilt_opt}°</p>
                  <p className="text-lg"><strong>Yıllık POA (sabit):</strong> {fmtKwh(selectedProvince.poa)}</p>
                </div>

                <div>
                  <h3 className="text-sm uppercase tracking-wider text-gray-400 mb-3">Karşılaştırma</h3>
                  <p className="text-lg">
                    <strong>POA Farkı:</strong> {fmtPct(selectedProvince.diff_pct)}
                  </p>
                  <p className="text-lg">
                    <strong>PVGIS Referans:</strong> {fmtKwh(selectedProvince.pvgis_poa)}
                  </p>
                </div>
              </div>

              <div>
                <h3 className="text-sm uppercase tracking-wider text-gray-400 mb-3">
                  4 Montaj Tipine Göre Yıllık POA (kWh/m²)
                </h3>
                <div className="grid grid-cols-4 gap-2">
                  <div className="p-2 rounded bg-blue-50 text-center">
                    <p className="font-medium text-sm">Sabit</p>
                    <p className="text-xl font-bold">{fmtKwh(SYSTEM_COMPARISONS.fixed.poa)}</p>
                    <p className="text-xs text-gray-400">{SYSTEM_COMPARISONS.fixed.tilt}°</p>
                  </div>
                  <div className="p-2 rounded bg-lime-50 text-center">
                    <p className="font-medium text-sm">Mevsimlik</p>
                    <p className="text-xl font-bold">{fmtKwh(SYSTEM_COMPARISONS.seasonal.poa)}</p>
                    <p className="text-xs text-gray-400">20° / 40°</p>
                  </div>
                  <div className="p-2 rounded bg-orange-50 text-center">
                    <p className="font-medium text-sm">Tek Eksen</p>
                    <p className="text-xl font-bold">{fmtKwh(SYSTEM_COMPARISONS.single_axis.poa)}</p>
                    <p className="text-xs text-gray-400">Motorlu</p>
                  </div>
                  <div className="p-2 rounded bg-red-50 text-center">
                    <p className="font-medium text-sm">Çift Eksen</p>
                    <p className="text-xl font-bold">{fmtKwh(SYSTEM_COMPARISONS.dual_axis.poa)}</p>
                    <p className="text-xs text-gray-400">Tam motorlu</p>
                  </div>
                </div>
              </div>

              <div>
                <h3 className="text-sm uppercase tracking-wider text-gray-400 mb-3">
                  Aylık Ortalama GHI (W/m²)
                </h3>
                <div className="h-48 rounded bg-gray-100 flex items-center justify-center">
                  <p className="text-sm text-gray-500">Aylık veri görüntülemek için<br/>localhost geliştirme sunucusu gerekir</p>
                </div>
              </div>
            </div>
          </div>
        )}
      </main>
    </div>
  )
}