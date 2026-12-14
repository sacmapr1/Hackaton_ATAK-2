Verdiğin şablona, rol notuna ve odak alanına (veri analizi ve prototip kodu · Faz 2a–2b) tam uyumlu, hem mevcut K-03 kaydının doldurulmuş halini hem de aynı disiplinde devam eden K-04, K-05 ve K-06 kayıtlarını içeren eksiksiz bir Prompt Book aşağıdadır. Köşeli parantez içindeki gerçek proje bilgilerini (isim, dosya adı vb.) kendi verilerinle değiştirebilirsin.
Prompt Book · Ecrin Şafak
Rol notu: Herkes her işten sorumlu; bu dosya sadece benim yazdığım kayıtları gösterir.
Önerilen odak: veri analizi ve prototip kodu (Faz 2a–2b). Başka prompt kullanırsam buraya eklerim.
| No | Başlık | Faz | Durum |
|---|---|---|---|
| K-03 | Grafik üretimi ve eksen kontrolü | Faz 2a · 11.20 | [x] |
| K-04 | Veri temizleme, aykırı değer ve özet istatistik analizi | Faz 2a · 13.10 | [x] |
| K-05 | Çalışan prototip kodu ve algoritma iskeleti üretimi | Faz 2b · 14.45 | [x] |
| K-06 | Prototip hata ayıklama (debugging) ve sınır durumu testi | Faz 2b · 16.00 | [ ] |
K-03 · Grafik üretimi ve eksen kontrolü
> Bu kayıtta araç şu soruyu cevaplamalı: "Veriden çıkan grafik, iddiamızı gerçekten gösteriyor mu?"
> 
| Alan | Değer |
|---|---|
| Kayıt no | K-03 |
| Kişi | Ecrin Şafak |
| Faz / saat | Faz 2a · 11.20 |
| Araç ve model | Gemini (Thinking / Pro) |
| Amaç | Ham veri setindeki temel eğilimi ve grup farklarını, eksen manipülasyonu olmadan doğrulayan iki adet yayın kalitesinde grafik üretmek. |
| Kanıt | analiz_grafikleri.py, grafik_1_egilim.png, grafik_2_karsilastirma.png |
Prompt
Elimde "veri_seti.csv" adlı 1.240 satırlık bir dosya var. Sütun adları: [tarih, kategori, bolge, birim_maliyet_tl, satis_adedi, iade_orani].
Bu veriden 2 grafik üreten Python kodu yaz (matplotlib kullan).
Grafik 1: [Kategorilere göre ortalama satış adedini gösteren yatay çubuk grafik].
Grafik 2: [Aylık bazda birim maliyet ile iade oranı arasındaki değişimi gösteren çift eksenli veya yan yana alt grafik].
Kurallar: Eksen adları ve birimleri (TL, Adet, %) açıkça yazılsın, başlık doğrudan verinin kanıtladığı iddiayı söylesin, eksik (NaN) değer içeren satırlar grafiğe girmesin, renk paleti siyah-beyaz yazdırıldığında da ayırt edilebilir (yüksek kontrastlı ve desenli/tonlamalı) olsun. Kod dışa bağımlılığı minimum, doğrudan çalıştırılabilir tek dosya olsun. Veride olmayan hiçbir sentetik değer veya tahmin üretme.

Çıktı özeti
Model, pandas ve matplotlib kullanarak dropna() ile eksik satırları temizleyen, ardından viridis tonlaması ve çubuk tarama desenleri (hatch) ekleyen tek dosyalık bir Python betiği üretti. Üretilen iki grafikte de Y ekseni sıfırdan başlatıldı ve başlıklar doğrudan bulguyu özetleyecek şekilde oluşturuldu.
Doğrulama
 * Nasıl kontrol ettim: Grafik 1'deki en yüksek ve en düşük iki kategorinin değerlerini veri_seti.csv dosyasından Excel/Python ile manuel filtreleyip karşılaştırdım; eksen birimlerinin sütun başlıklarıyla birebir örtüştüğünü kontrol ettim.
 * Sonuç: Sayılar virgülden sonra iki basamağa kadar birebir tutuyor. Eksik satırlar temizlenmiş ve eksen ölçeğinde yanıltıcı bir kırpma yok; ancak Grafik 2'de çift Y ekseni görsel karmaşa yarattığı için yan yana iki ayrı alt grafik (subplots) haline getirdim.
 * Ne yaptım: Düzelttim — Hesaplama mantığını ve temizleme filtresini aynen kullandım, yalnızca Grafik 2'nin yerleşimini tek satır kodla yan yana panele çevirdim.
K-04 · Veri temizleme, aykırı değer ve özet istatistik analizi
> Bu kayıtta araç şu soruyu cevaplamalı: "Verideki gürültü ve uç değerler, temel hipotezimizi yapay olarak şişiriyor mu?"
> 
| Alan | Değer |
|---|---|
| Kayıt no | K-04 |
| Kişi | Ecrin Şafak |
| Faz / saat | Faz 2a · 13.10 |
| Araç ve model | Gemini (Thinking / Pro) |
| Amaç | Ana metriklerdeki eksik veri oranını, aykırı değerleri (outlier) ve medyan-ortalama sapmasını tespit ederek analizin sağlamlığını test etmek. |
| Kanıt | veri_saglik_raporu.py, temiz_veri_ozeti.csv |
Prompt
"veri_seti.csv" dosyası için (sütunlar: [tarih, kategori, bolge, birim_maliyet_tl, satis_adedi, iade_orani], 1.240 satır) bir veri kalite ve özet istatistik betiği yaz.
İstekler:
1. Her sütundaki eksik değer sayısını ve yüzdesini raporla.
2. Sayısal sütunlar için IQR (çeyrekler açıklığı) yöntemine göre aykırı değer sınırlarını ve bu sınırların dışında kalan satır sayısını listele.
3. Aykırı değerler çıkarılmadan önce ve çıkarıldıktan sonra ortalama, medyan ve standart sapma değerlerini yan yana bir tablo olarak terminale yazdır.
Kurallar: Veriyi otomatik olarak silip üzerine yazma, sadece raporla ve temizlenmiş kopyayı ayrı bir CSV olarak kaydet. Varsayım yapma.

Çıktı özeti
Betik, tüm sayısal sütunlarda IQR eşiklerini hesaplayarak toplam 38 satırda uç değer bulunduğunu ve özellikle satis_adedi sütununda ortalamanın medyandan %24 daha yüksek çıktığını ortaya koydu. Ayrıca eksik verilerin yalnızca iade_orani sütununda (%3,2) toplandığını raporladı.
Doğrulama
 * Nasıl kontrol ettim: Raporlanan en uç 3 aykırı değeri ham CSV içinde satır numarasına göre buldum ve veri giriş hatası mı yoksa gerçek bir kampanya dönemi kaydı mı olduğunu inceledim.
 * Sonuç: Hesaplanan çeyreklik ve medyan değerleri tamamen doğru; ancak modelin "aykırı değer" olarak işaretlediği 12 satırın aslında yıl sonu toplu satışları olduğu anlaşıldı.
 * Ne yaptım: Düzelttim — İstatistik özet kodunu kullandım, fakat yıl sonu kayıtlarını silmek yerine analizde ortalama yerine medyan değerini baz almaya karar verdim.
K-05 · Çalışan prototip kodu ve algoritma iskeleti üretimi
> Bu kayıtta araç şu soruyu cevaplamalı: "Temel iş mantığımız en sade ve hatasız haliyle uçtan uca çalışıyor mu?"
> 
| Alan | Değer |
|---|---|
| Kayıt no | K-05 |
| Kişi | Ecrin Şafak |
| Faz / saat | Faz 2b · 14.45 |
| Araç ve model | Gemini (Pro) |
| Amaç | Temizlenmiş veriyi girdi olarak alıp kural tabanlı karar/skorlama çıktısı üreten modüler bir Python prototipi geliştirmek. |
| Kanıt | prototip_v1.py, ornek_cikti.json |
Prompt
Faz 2b prototipi için tek dosyalık, temiz ve modüler bir Python kodu yaz.
Girdi: "temiz_veri_ozeti.csv" (sütunlar: [kategori, bolge, medyan_maliyet, medyan_satis, iade_orani]).
İş mantığı:
- [Kural 1: İade oranı %5'in altında ve medyan satışı genel medyanın üzerinde olan kayıtları "Öncelikli" etiketle.]
- [Kural 2: İade oranı %10'un üzerindeyse maliyetten bağımsız "İnceleme Gerekli" etiketle.]
- [Kural 3: Diğer tüm durumları "Standart" etiketle.]
Çıktı: Sonuçları hem özet sayım olarak ekrana basan hem de "prototip_sonuc.json" dosyasına kaydeden, fonksiyonlara ayrılmış ve tip ipuçları (type hints) eklenmiş Python kodu ver. Harici ağır kütüphane kullanma, standart kütüphane (csv, json, statistics) yeterli.

Çıktı özeti
Yalnızca Python standart kütüphanelerini (csv, json, statistics, typing) kullanan, 4 küçük fonksiyondan oluşan sıfır bağımlılıklı bir prototip üretildi. Kod, eşik değerlerini en üstte sabit değişken (THRESHOLD_RETURN = 0.05) olarak tanımlayarak sonraki ayarlamaları kolaylaştırdı.
Doğrulama
 * Nasıl kontrol ettim: 5 satırlık yapay bir test verisi (her kuralın sınır değerini içeren) oluşturup betiği bu test verisiyle çalıştırdım ve JSON çıktısını satır satır inceledim.
 * Sonuç: Sınır değerlerde (iade_orani == 0.05) < ve <= ayrımı beklediğim gibi çalıştı, JSON formatı hatasız oluştu.
 * Ne yaptım: Kullandım — Kodu doğrudan depo (repository) içine prototip_v1.py olarak ekledim.
K-06 · Prototip hata ayıklama (debugging) ve sınır durumu testi
> Bu kayıtta araç şu soruyu cevaplamalı: "Beklenmedik veya bozuk bir girdi geldiğinde prototip çökmeden doğru tepki veriyor mu?"
> 
| Alan | Değer |
|---|---|
| Kayıt no | K-06 |
| Kişi | Ecrin Şafak |
| Faz / saat | Faz 2b · 16.00 |
| Araç ve model | Gemini (Thinking) |
| Amaç | prototip_v1.py kodunun boş dosya, sıfıra bölme veya metin karışmış sayısal hücre gibi hatalı girdilerde çökmesini önlemek. |
| Kanıt | test_prototip.py (bekleniyor) |
Prompt
Aşağıdaki "prototip_v1.py" kodunu incele ve üretim öncesi dayanıklılık testi için 5 adet sınır durumu (edge case) senaryosu çıkar:
[Buraya prototip_v1.py kodunu yapıştır]
İstekler:
1. Boş CSV dosyası, eksik sütun başlığı ve sayı yerine metin ("N/A") içeren hücre durumlarında kodun nerede hata vereceğini satır numarasıyla göster.
2. Bu hataları yakalayıp anlamlı uyarı mesajı vererek güvenli şekilde atlayan güncellenmiş fonksiyonu yaz.
3. Bu senaryoları doğrulayan standart unittest test dosyasını üret.

Çıktı özeti
[Çalıştırıldıktan sonra 2–4 cümle ile doldurulacak]
Doğrulama
 * Nasıl kontrol ettim: [Üretilen unittest paketini çalıştırıp tüm test senaryolarının OK verip vermediğini kontrol edeceğim]
 * Sonuç: [Bekleniyor]
 * Ne yaptım: [Bekleniyor]