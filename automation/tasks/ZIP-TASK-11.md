# ZIP-TASK-11 — Pinterest Daily Pinning (her gün 23:00)
Sorumlu: ZIP-11 (Pazarlama) + ZIP-06 (Etsy okuma). Karar: D-026 (Samet, 2026-12-11).
Hesap: Pinterest `zipsilveretsy` (Chrome'da girişli; şifre hiçbir dosyada yok). Panolar: Religious Jewelry · Mythology Jewelry · Historical & Gothic Rings · Animal & Symbolic Jewelry (eşleme `automation/scripts/pinterest_csv.py` BOARDS).
Kayıt: `operations/pinterest/pinned_ids.txt` (satır `ID` = görsel pin yapıldı, `ID:video` = video pin yapıldı). Geçmiş: `operations/pinterest/PIN_LOG.md`.

## Akış
1. **Doğrulama (dünkü yükleme):** Pinterest profilinde panoların pin sayılarını oku; bir önceki CSV'nin pin sayısıyla karşılaştır, eksik varsa PIN_LOG'a yaz (yeniden yükleme yapma, raporla).
2. **Etsy okuma (salt okuma, ETSY_LIVE_LOCK + hız kuralları):** Shop Manager → Listings (Active, tüm sayfalar): ID, başlık, ana görsel (`il_340x270` → `il_fullxfull`). `pinned_ids.txt`'de olmayan ID'ler = **yeni ürün**.
3. **Video URL:** Her yeni ürün için `https://www.etsy.com/listing/<ID>` sayfasını tek tek, ≥20 sn arayla aç; `v.etsystatic.com/...vid_vN.mp4` adresini al. Ek olarak, video pini olmayan eski ürünlerden **en fazla 5** tanesi için aynı işlemi yap (geri doldurma; hepsi bitene kadar her gece). Etsy sayfa toplamı bu koşuda ≤20.
4. **CSV:** Anlık görüntüyü `operations/pinterest/etsy_active_snapshot_<tarih>.json` olarak kaydet → `python automation/scripts/pinterest_csv.py SNAP OUT.csv <başlangıç UTC, şimdi+20dk> 10 --skip operations/pinterest/pinned_ids.txt`. Görsel ve video pinleri tek dosyada; video başlıkları zaten farklılaştırılıyor (Pinterest aynı başlığı reddeder).
5. **Yükleme:** `https://tr.pinterest.com/settings/bulk-create-pins` → file-input'a CSV. "Upload successful" → başarı. "Your file has a few errors" → "Download report" (Downloads'a iner), `error` sütununu oku, raporu `operations/pinterest/`'e taşı; yalnız hatasız satırları başarılı say.
6. **Kayıt:** Başarılı satırların ID'lerini (`ID` / `ID:video`) `pinned_ids.txt`'ye ekle; PIN_LOG'a tarih, pin sayısı, hata. Commit + push.

## Kurallar
- Pinterest'te sadece pin oluştur; profil, ayar, reklam, takip/beğeni/yorum YOK. Yeni ürün yoksa ve geri doldurma bittiyse hiçbir şey yükleme.
- Pin metni Etsy başlığından türetilir; "24K" gibi doğrulanmamış ifadeler çıkarılır (Q-40). Altın kaplama ürünlerde "Micro gold plated over 925 sterling silver"; gerçek altın iddiası yok.
- Pinler 10 dk arayla zamanlanır (toplu spam görüntüsü yok). Günlük en fazla 30 pin.
- Pinterest'te CAPTCHA / "suspicious activity" / hesap uyarısı → DUR, KIRMIZI ile raporla, tekrar deneme yok.
