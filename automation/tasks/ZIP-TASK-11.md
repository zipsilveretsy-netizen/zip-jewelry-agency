# ZIP-TASK-11 — Pinterest Daily Pinning (her gün 23:00)
Sorumlu: ZIP-11 (Pazarlama). Kararlar: D-026 (kanal), D-036 (Etsy verisi yalnız resmi API'den).
Hesap: Pinterest `zipsilveretsy` (Chrome'da girişli; şifre hiçbir dosyada yok). Panolar: Religious Jewelry · Mythology Jewelry · Historical & Gothic Rings · Animal & Symbolic Jewelry (eşleme `automation/scripts/pinterest_csv.py` BOARDS).
Kayıt: `operations/pinterest/pinned_ids.txt` (satır `ID` = görsel pin Pinterest'te DOĞRULANDI, `ID:video` = video pin doğrulandı). Geçmiş: `operations/pinterest/PIN_LOG.md`.

**Etsy'ye Chrome ile GİRİLMEZ (D-028/D-036).** Etsy verisi yalnız `automation/scripts/pinterest_snapshot.py` (resmi API, salt okuma). Chrome yalnız Pinterest için.

## Akış
1. **Doğrulama (önceki yükleme):** Pinterest'te `/zipsilveretsy/_saved/` (pano pin sayıları) ve `/zipsilveretsy/scheduled-pins/` sayfalarını oku. Önceki koşunun manifest'indeki (`operations/pinterest/bulk_<tarih>_manifest.json`) pinler panolarda veya zamanlanmış listede görünüyorsa o ID'leri `pinned_ids.txt`'ye ekle. Görünmeyenler eklenmez (bu koşuda yeniden denenir). "Upload successful" tek başına başarı SAYILMAZ (2026-12-11 dersi).
2. **Etsy verisi (API):** `PYTHONUTF8=1 python automation/scripts/pinterest_snapshot.py operations/pinterest/etsy_active_snapshot_<tarih>.json` → aktif ilanlar, ana görsel, video URL'si. HTTP hatası / 429 → dur, KIRMIZI.
3. **CSV:** `python automation/scripts/pinterest_csv.py SNAP operations/pinterest/bulk_<tarih>.csv <başlangıç UTC, şimdi+20dk> 10 --skip operations/pinterest/pinned_ids.txt --max 30`. Öncelik: görsel pini olmayan ürünler, sonra video pinleri. Başlıklar betikte benzersizleştirilir. "0 pin" → yükleme yok.
4. **Yükleme:** `https://tr.pinterest.com/settings/bulk-create-pins` → file-input'a CSV. Sonuç "a few errors" ise "Download report" → `operations/pinterest/bulk_<tarih>_report.csv`; hata varsa dosyanın HİÇ işlenmemiş olabileceğini varsay, hatalı satırları çıkarıp aynı koşuda en fazla 1 kez yeniden yükle.
5. **Kayıt:** PIN_LOG'a tarih, yüklenen pin sayısı, hata. `pinned_ids.txt`'ye bu koşuda EKLEME YAPMA (doğrulama ertesi koşuda, adım 1). Commit + push.

## Kurallar
- Pinterest'te sadece pin oluştur; profil, ayar, reklam, takip/beğeni/yorum YOK.
- Pin metni Etsy başlığından türetilir. Altın kaplama ürünlerde "Micro gold plated over 925 sterling silver"; "24K Gold Plated" kullanılabilir (D-035), gerçek altın iddiası yok.
- Pinler 10 dk arayla zamanlanır. Günlük en fazla 30 pin.
- Pinterest'te CAPTCHA / "suspicious activity" / hesap uyarısı → DUR, KIRMIZI ile raporla, tekrar deneme yok.
