# ETSY_SPEED_RULES — Etsy hız ve kısıt kuralları (KESİN)
Kaynak: PlushNestCraft referans paketi (D-006). O mağaza toplu/paralel otomasyon yüzünden iki kez "Access is temporarily restricted" kısıtı yedi.

1. Etsy'de aynı anda **tek iş, tek sekme**. Paralel sekme, paralel istek, aynı anda iki görev YOK.
2. Etsy istekleri/sayfa geçişleri arasında **en az 20 saniye**.
3. Bir oturumda en fazla **30 ilan düzenleme** veya **60 sayfa okuma**, sonra en az **1 saat** ara.
4. İlk 429, "unusual activity" veya "Access is temporarily restricted" → TÜM işi durdur, yeniden deneme YOK, en az 1 saat bekle, Samet'e `KIRMIZI:` bildir.
5. Toplu tarama yapma; veriyi önce yerel dosyalardan (registry, ürün klasörü) al.
6. Etsy'de JavaScript ile alan değeri atamak çoğu alanda KAYDETMEZ: gerçek tıklama ve gerçek tuş kullan. Düğmeleri koordinatla değil, sayfada bulunan referansla tıkla.
7. Uzun JS döngüsü gerekiyorsa sayfada arka planda başlat, sonucu `window` değişkenine yaz, sonra oku (eklenti çağrısı ~45 sn'de zaman aşımına uğrar).
8. "Başarılı" mesajı yetmez: her değişiklikten sonra sayfayı yenile/yeniden aç ve hedefte doğrula.
9. Fotoğraf sırasını sürükleyerek değiştirme (kapak bozulabiliyor): sıra için sil ve doğru sırayla yeniden yükle.
10. Dosya yüklemede tek çağrıda ~10 MB sınırı: büyük video/foto setini parçalara böl.
11. İş bitince açtığın tüm sekmeleri kapat, kilidi bırak.
12. Satan canlı ilan yeniden yazılmaz (referans mağazada 34 satan ilanın yeniden yazılması satışları %34 düşürdü).
