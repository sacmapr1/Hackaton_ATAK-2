# Prompt Book — Mehmet Tarık Tekten

**Kayıt Sahibi:** Mehmet Tarık Tekten

**Rol Notu:** Herkes her işten sorumlu; bu dosya sadece Mehmet Tarık Tekten'in yazdığı kayıtları gösterir.

**Önerilen Odak:** Veri analizi ve prototip kodu (Faz 2a–2b). Başka prompt kullanılırsa buraya eklenir.

**Notlar:** Saat alanları kendi çalışma kaydına göre doldurulmalıdır. Bu kayıtlardaki "Araç" alanı **Freebuff (Buffy)** kod ajanını ifade eder; ayrıca doküman içinde atıfta bulunulan kaynak dosyalar arasında `index.html` ve `ATAKSAN_Kaynaklar.pdf` yer alır.

---

## Genel Kayıt Özeti (K-01 – K-10)

| No | Başlık | Faz | Durum | Kişi | Araç |
| --- | --- | --- | --- | --- | --- |
| K-01 | Harita alanının onarımı | Faz 2b 14.12 | `[x]` | Mehmet Tarık Tekten | Freebuff Buffy (kod ajanı) |
| K-02 | Tek dosya olarak dışa aktarma | Faz 2b 14.12 | `[x]` | Mehmet Tarık Tekten | Freebuff Buffy (kod ajanı) |
| K-03 | Tek dosya paket, 403 hatasının çözümü | Faz 2b 14.12 | `[x]` | Mehmet Tarık Tekten | Freebuff Buffy (kod ajanı) |
| K-04 | Dosyayı `file://` ile gerçek kullanım gibi test etme | Faz 2a 14.12 | `[~]` yarıda kesildi | Mehmet Tarık Tekten | Freebuff Buffy (kod ajanı) |
| K-05 | "8 mini AI" iddiasının denetimi | Faz 2a 14.12 | `[x]` | Mehmet Tarık Tekten | Freebuff Buffy (kod ajanı) |
| K-06 | Gerçek hesap ve doğru veri talebi | Faz 2a 14.12 | `[x]` | Mehmet Tarık Tekten | Freebuff Buffy (kod ajanı) |
| K-07 | "Gerçekten AI mı?" sorusu | Faz 2a 14.12 | `[x]` | Mehmet Tarık Tekten | Freebuff Buffy (kod ajanı) |
| K-08 | 8 küçük eğitilmiş model + kaynak PDF | Faz 2b 14.12 | `[x]` | Mehmet Tarık Tekten | Freebuff Buffy (kod ajanı) |
| K-09 | Grup içi ortalama + aylık/yıllık verim | Faz 2a 14.12 | `[x]` | Mehmet Tarık Tekten | Freebuff Buffy (kod ajanı) |
| K-10 | Bu prompt book | Faz 2a 14.12 | `[x]` | Mehmet Tarık Tekten | Freebuff Buffy (kod ajanı) |



---

## Detaylı Prompt Kayıtları

### K-01: Harita alanının onarımı

* **Kayıt no:** K-01
* **Kişi:** Mehmet Tarık Tekten
* **Faz / saat:** Faz 2b 14.12
* **Araç ve model:** Freebuff Buffy (kod ajanı)
* **Amaç:** Harita alanı boş veya bozuk görünüyordu; saha seçiminin çalışması sağlanmak istendi.
* **Kanıt:** `index.html`, Preview sekmesi ağ kayıtları
* **Prompt:** `fix the map area`
* **Çıktı özeti:** Açık temada OpenStreetMap ve koyu temada Esri Dark olmak üzere anahtarsız harita sunucuları kullanıldı. Görünüm sahaya otomatik yakınlaşacak ve harita kaydırıldığında alt katman da aynı merkeze gelecek şekilde düzenlendi. Sunucu çalışmadığında "Çevrimdışı yerel harita" etiketi gösterilerek tuval haritasının devreye girmesi sağlandı.
* **Doğrulama:**
* **Nasıl kontrol ettim:** Preview sekmesinde harita karolarının ağ kodları ve yüklü karo sayısı okundu; konsol hataları ile harita kutusunun kart içindeki ölçüsü kontrol edildi.
* **Sonuç:** Açık temada $12/12$, koyu temada 10–24 karo 200 HTTP durum koduyla yüklendi; konsol hatası oluşmadı ve harita kutusu kartın içinde kaldı.
* **Ne yaptım:** Kullandım — çevrimdışı yol bu ortamda denenemedi; kullanıcı kendi ağında görecek.





---

### K-02: Tek dosya olarak dışa aktarma

* **Kayıt no:** K-02
* **Kişi:** Mehmet Tarık Tekten
* **Faz / saat:** Faz 2b 14.12
* **Araç ve model:** Freebuff Buffy (kod ajanı)
* **Amaç:** Uygulamayı tek dosya olarak paylaşabilmek.
* **Kanıt:** `index.html` (tek dosya)
* **Prompt:** `how can  export it`
* **Çıktı özeti:** Uygulamanın tek dosya olduğu ve kopyalanıp çift tıkla açılabileceği açıklandı. Harita kütüphanesinin internetten çekildiği, dolayısıyla bağlantı gerektiği belirtildi ve bağlantı seçeneği sunuldu.
* **Doğrulama:**
* **Nasıl kontrol ettim:** Dosya boyutu ve dış bağlantı sayısı incelendi.
* **Sonuç:** Tek dosya mimarisi korundu; ancak Leaflet kütüphanesinin CDN üzerinden geldiği bilgisi yanıta eklendi.
* **Ne yaptım:** Kullandım — eksik kalan kütüphane sorunu K-03'te çözüldü.





---

### K-03: Tek dosya paket, 403 hatasının çözümü

* **Kayıt no:** K-03
* **Kişi:** Mehmet Tarık Tekten
* **Faz / saat:** Faz 2b 14.12
* **Araç ve model:** Freebuff Buffy (kod ajanı)
* **Amaç:** Gönderilen tek dosyada haritanın açılmaması ve 403 hatası görünmesi sorununu gidermek.
* **Kanıt:** `index.html` (tek dosya), ağ kayıtları
* **Prompt:** `can you make it one final app with no shortcut becouwse if  send index html it opens but maps dont open it says 403`
* **Çıktı özeti:** Leaflet kütüphanesi dosyanın içine gömülerek dışarıdan indirme ihtiyacı kaldırıldı. Harita için üç sunucu sıraya alındı; ilk sunucu 403 hatası verirse sıradakine geçiş yapılması, tamamı düşerse yerel tuval haritasının çizilmesi kurgulandı.
* **Doğrulama:**
* **Nasıl kontrol ettim:** İlk sunucu bilerek bozuk adrese çevrilip sayfa yenilendi ve ağ kayıtları incelendi; ardından eski hâline döndürüldü.
* **Sonuç:** Bozuk sunucuda harita Esri Street'e geçti ve saha göründü; `unpkg` isteği sayısı 0 oldu ve konsol hatası görülmedi.
* **Ne yaptım:** Kullandım — gerçek 403 alan ağda test edilmedi; sıra mantığı bozuk adresle doğrulandı.





---

### K-04: Dosyayı file:// ile gerçek kullanım gibi test etme

* **Kayıt no:** K-04
* **Kişi:** Mehmet Tarık Tekten
* **Faz / saat:** Faz 2a 14.12
* **Araç ve model:** Freebuff Buffy (kod ajanı)
* **Amaç:** Dosya çift tıklamayla (`file://` adresiyle) açıldığında harita ve ağ kodlarının durumunu görmek.
* **Kanıt:** (kayıt yarıda kesildi)
* **Prompt:** `Please check the map the way I actually use it: copy index.html to a temp folder, open it with a double-click (file:// address, not the preview server) and tell me what the map shows. If a headless browser can open that address, use it and report the network codes.`
* **Çıktı özeti:** Kopya geçici klasöre alındı ve başsız tarayıcı için `puppeteer-core` kurulumuna başlandı; ancak kurulum bitmeden işlem kullanıcı tarafından durduruldu ve `file://` ölçümü ile ağ kodları raporu üretilmedi.
* **Doğrulama:**
* **Nasıl kontrol ettim:** Yalnızca Chrome ve Edge yolları ile geçici klasör kontrol edildi.
* **Sonuç:** Ölçüm yapılamadı; kayıt kanıtsız kaldı.
* **Ne yaptım:** Reddettim (kenara aldım) — kanıt üretilmediği için sonuç olarak yazılamaz; tekrar çalıştırılırsa bu satır güncellenmeli.





---

### K-05: "8 mini AI" iddiasının denetimi

* **Kayıt no:** K-05
* **Kişi:** Mehmet Tarık Tekten
* **Faz / saat:** Faz 2a 14.12
* **Araç ve model:** Freebuff Buffy (kod ajanı)
* **Amaç:** Uygulamada gerçekten 8 yapay zekâ modeli bulunup bulunmadığını netleştirmek.
* **Kanıt:** `index.html`, 8 modülün puan formülleri
* **Prompt:** `ineed ask two more things is it uses 8 mini ai for future predict`
* **Çıktı özeti:** Denetim sonucunda 8 modül bulunduğu ancak hiçbirinin eğitilmiş yapay zekâ modeli olmadığı ortaya kondu. Puanların açıklık indeksi, gölge açısı, hücre sıcaklığı ve LCOE marjı gibi katsayı ve formüllerle üretildiği; 2035 projeksiyonunun da puan ortalamasından elde edilen tek bir eğilim katsayısına dayandığı belirlendi.
* **Doğrulama:**
* **Nasıl kontrol ettim:** Modül puanlarının üretildiği kod satırları ve projeksiyon formülü okundu; eğitim verisi, ağırlık veya dış servis çağrısı arandı.
* **Sonuç:** Ağırlık, eğitim veya API çağrısı bulunmadı; mevcut iddia kodla uyuşmuyordu.
* **Ne yaptım:** Düzelttim — bulgu olduğu gibi aktarıldı ve "mini zekâ" etiketinin yanıltıcı olduğu ifade edildi.





---

### K-06: Gerçek hesap ve doğru veri talebi

* **Kayıt no:** K-06
* **Kişi:** Mehmet Tarık Tekten
* **Faz / saat:** Faz 2a 14.12
* **Araç ve model:** Freebuff Buffy (kod ajanı)
* **Amaç:** Sahte veri yerine gerçek veri ve gerçek hesap kullanmak.
* **Kanıt:** `index.html`, ağ kayıtları, kaynak PDF
* **Prompt:** `They need to be real accounts, and the data must also be accurate.` *(Seçenek sorusuna verilen yanıt: "real ai's they should be artifical intelegence" "Both weather and prices")*
* **Çıktı özeti:** Hava ve fiyat verisi ayrı ele alındı. Hava verisi için anahtarsız NASA POWER servisi bağlanarak sahaya ait gerçek saatlik yıllık seri indirildi; yapay zekâ için üç sağlayıcılı anahtar alanı oluşturuldu. Fiyat tarafında ise EPİAŞ'ın kayıt ve sabit IP gerektirdiği, ücretli servislerin de tarayıcıdan çağrıya izin vermediği saptandı.
* **Doğrulama:**
* **Nasıl kontrol ettim:** NASA isteğinin ağ kodu, dönen seri ve üretilen yıllık üretim değeri incelendi; tarayıcıdan AI çağrısının CORS başlıkları ayrı bir istemciden denendi.
* **Sonuç:** Hava isteği 200 koduyla başarılı oldu; Konya için pik $1024\text{ W/m}^2$, $2254\text{ kWh/kWp}$ ve yıllık $225.442\text{ kWh}$ değerleri elde edildi. AI çağrıları tarayıcıdan sunucuya ulaştı (deneme anahtarıyla "anahtar geçersiz" yanıtı alındı); fiyat servisleri ise elendi.
* **Ne yaptım:** Düzelttim ve kısmen reddettim — hava verisi gerçek kaynağa geçirildi, fiyat için canlı kaynak bulunamadığı açıkça belirtildi.





---

### K-07: "Gerçekten AI mı?" sorusu

* **Kayıt no:** K-07
* **Kişi:** Mehmet Tarık Tekten
* **Faz / saat:** Faz 2a 14.12
* **Araç ve model:** Freebuff Buffy (kod ajanı)
* **Amaç:** Gelecek verisinin gerçekten yapay zekâ ile kestirilip kestirilmediğini öğrenmek.
* **Kanıt:** `index.html`, 2010–2035 serisinin hesap satırları
* **Prompt:** `is it realy uses al for guesing future data`
* **Çıktı özeti:** Yanıtın "hayır" olduğu belirtildi; 2026–2035 değerlerinin 2010–2025 ölçümlerine çizilen doğrusal eğilimin yarısının sürdürülmesiyle ve buna sıcaklık katsayısı ile yıllık %0,5 yaşlanma eklenerek hesaplandığı açıklandı. Eğitilmiş model, ağırlık veya öğrenme bulunmadığı ifade edilerek tarayıcıda eğitilen küçük model ya da yayınlanmış iklim projeksiyonları olmak üzere iki yol önerildi.
* **Doğrulama:**
* **Nasıl kontrol ettim:** Eğilim katsayısı ve sönümleme çarpanının kodu okundu; tablodaki 2010 ve 2035 değerleri bu formülle karşılaştırıldı.
* **Sonuç:** Tablo formülle tutarlı bulundu; üretilen değerlerin yapay zekâ değil istatistiksel hesap olduğu doğrulandı.
* **Ne yaptım:** Düzelttim — iddia düzeltildi ve kullanıcıya iki alternatif yol sunuldu.





---

### K-08: 8 küçük eğitilmiş model + kaynak PDF

* **Kayıt no:** K-08
* **Kişi:** Mehmet Tarık Tekten
* **Faz / saat:** Faz 2b 14.12
* **Araç ve model:** Freebuff Buffy (kod ajanı)
* **Amaç:** 8 modelin gerçekten eğitilmesini sağlamak ve tüm kaynakları uygulama içinde değil bir PDF belgesinde toplamak.
* **Kanıt:** `index.html`, `ATAKSAN_Kaynaklar.pdf` (4 sayfa)
* **Prompt:** `we should uses small traained models (8 OF THEM they grouped 2vs 2vs 2vs 2 and one group for wheather one is suns location one is nearest buildings shadows and location) and you should give all source for all of things not in the app but at a pdf`
* **Çıktı özeti:** Tarayıcıda eğitilen 8 küçük ridge regresyon modeli hava, güneş konumu, yapı-gölge ve sistem grupları altında kuruldu; her modelin örnek sayısı ve $R^2$ değeri arayüzde görünür kılındı. Veri kaynakları, elenen kaynaklar, fizik formülleri, 8 modelin eğitim verisi, ekonomi varsayımları ve bağlantıları içeren 4 sayfalık `ATAKSAN_Kaynaklar.pdf` üretildi.
* **Doğrulama:**
* **Nasıl kontrol ettim:** Sayfadaki model tablosu ve $R^2$ değerleri okundu; eğitim setlerindeki hatalı değerler ayıklandı ve PDF'in sayfa sayısı ile boyutu kontrol edildi.
* **Sonuç:** Güneş modelinin enerjiyi iki kat sayması ($920$ yerine $1839\text{ kWh/m}^2$), negatif taban nedeniyle bir modelin `NaN` üretmesi ve kazanç modelinin $0,70$ gibi hatalı oran vermesi düzeltildi; tablo 8 satır ve kaynak PDF 4 sayfa olarak oluşturuldu.
* **Ne yaptım:** Düzelttim — $R^2 = 0$ veren model formülle düzeltildi ve kaynak PDF üretildi; PDF sayfaları görsel olarak incelenmedi.





---

### K-09: Grup içi ortalama + aylık/yıllık verim

* **Kayıt no:** K-09
* **Kişi:** Mehmet Tarık Tekten
* **Faz / saat:** Faz 2a 14.12
* **Araç ve model:** Freebuff Buffy (kod ajanı)
* **Amaç:** Her gruptaki iki modelin aynı hedefi farklı özelliklerle kestirip ortalamasının alınmasını sağlamak ve verimi ay ay, yıl yıl görüntülemek.
* **Kanıt:** `index.html`, model tablosu, 2010–2035 aylık verim tablosu
* **Prompt:** `no not like that groups should search same things inside of group and take avarege and we should see effichiensy month by month year by year`
* **Çıktı özeti:** Her gruptaki iki modelin yıllık güneş, POA/GHI kazancı, gölgede kalan gün ışığı ve panel verimi hedeflerini farklı özelliklerle kestirmesi düzenlendi; grup değerinin iki modelin ortalaması ve model farkının ayrı bir gösterge olarak sunulması sağlandı. Buna ek olarak $16\text{ yıl} \times 12\text{ ay}$ panel verimi tablosu ile 2025–2035 aylık verim grafiği eklendi.
* **Doğrulama:**
* **Nasıl kontrol ettim:** Sayfa yenilenerek model tablosu satırları, grup ortalamaları ve fark değerleri okundu; verim tablosunda 2010, 2025 ve 2035 satırları ile grafik uzunluğu kontrol edildi.
* **Sonuç:** Tablo 8 model satırından oluştu; gölge grubunda A modeli %24,5 ile B modeli %14,0 arasında ayrıştı ve ortalama %19,3 (±5,3) hesaplandı. Verim tablosu 26 satır olarak oluştu; 2025 yılı için yaz %22,9, kış %24,4 ve yıl ortalaması %23,7 değerleri göründü ve konsol hatası çıkmadı.
* **Ne yaptım:** Kullandım — sonuçlar fiziksel beklentilerle tutarlı bulundu (sıcak hücre yazın verimi düşürüyor); tablo düzeni yalnızca metin üzerinden okundu, görsel olarak kontrol edilmedi.





---

### K-10: Bu prompt book

* **Kayıt no:** K-10
* **Kişi:** Mehmet Tarık Tekten
* **Faz / saat:** Faz 2a 14.12
* **Araç ve model:** Freebuff Buffy (kod ajanı)
* **Amaç:** O güne kadar yazılan tüm promptları belirlenen kalıpta kayda geçirmek.
* **Kanıt:** `Prompt_Book.md`, `Prompt_Book.pdf`
* **Prompt:** `buna göre sana şu ana kadar yazdığım tüm ptomptları prompt book yap`
* **Çıktı özeti:** Oturumdaki 10 prompt; kayıt no, kişi, faz, araç, amaç, kanıt, prompt, çıktı özeti ve doğrulama alanlarıyla tek bir kayıtta toplandı. Her kaydın yapılan işi ve ölçülen sonucu yansıtması sağlandı.
* **Doğrulama:**
* **Nasıl kontrol ettim:** Her kaydın prompt metni oturum mesajlarıyla eşleştirildi; faz ve durum alanları yapılan işe göre atandı ve kanıtsız kayıt (K-04) ayrıca işaretlendi.
* **Sonuç:** Toplam 10 kayıt oluşturuldu; K-04 kanıtsız olduğu için "yarıda kesildi" durumunda bırakıldı.
* **Ne yaptım:** Kullandım — kişi adı, saat ve araç modeli alanları kullanıcı tarafından doldurulmak üzere bırakıldı.