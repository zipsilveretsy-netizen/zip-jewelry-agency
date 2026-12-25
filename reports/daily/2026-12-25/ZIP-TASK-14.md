# ZIP-TASK-14 — Altın ikiz — 2026-12-25 14:01

Görev: Altın ikiz taslakları (D-046), en çok 8 ürün
Departman: ZIP-06 Etsy Operasyon / ZIP-03 Görsel
Tamamlanan işlemler: git pull (güncel) · `gold_twin.py scan` (salt okuma). **İşleme başlanmadı:** ETSY_LIVE_LOCK'u ZIP-00 tutuyor ("Aleksandra üretim fotoğrafı + kargo mesajı", alınma 14:00:54, geçerlilik 16:00:54). Kilit taze (2 saatten yeni) olduğu için kural gereği ezilmedi; fetch dahil hiçbir Etsy çağrısı yapılmadı, kilit alınmadı.
Doğrulanan bilgiler: 181 ilan · 78 eşli · 1 yalnız altın · 22 ikizi eksik → 8 `api` PENDING (Skull Snake and Rose 4647047654, Skull Solitaire 4647053508, Mountain 4647055213, Stratium 4647056251, Majestic Signet 4647059583, Koi Fish 4647060127, Gothic Royal 4647060709, Masonic 4647061185) + 14 `panel_copy` kolye (Samet kopya ID'si bekleniyor).
Eksik bilgiler: Kolyeler için panel kopya ID'leri.
Hatalar ve riskler: Yok (KIRMIZI yok). Çakışma yalnız zamanlama: ZIP-00 işi ile aynı saate denk geldi.
Onay bekleyen işlemler: Yok.
Sonraki adım: Yarın 14:00 koşusu aynı 8 `api` ürünü işler (kuyruk değişmedi). İstenirse ZIP-00 kilidi bıraktıktan sonra görev elle yeniden tetiklenebilir.
Senden bekleyen: 1) İstersen ZIP-00 işi bitince bugünkü altın ikiz koşusunu yeniden başlat. 2) Kolyeler (14) için panelde Copy yapıp kopya ID'lerini ilet.
