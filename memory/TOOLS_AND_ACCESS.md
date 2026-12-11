# TOOLS_AND_ACCESS — Araç ve erişim durumu
Son kontrol: 2026-12-10 (Claude Code bulut oturumu)

| Araç / Bağlantı | Durum | Not |
|---|---|---|
| Claude Code (bulut konteyner) | ✅ | Geçici dosya sistemi — git'e bağlanmalı (Q-01) |
| Ağ izinleri (Default ortam) | ✅ zipjewelrydesign.com, docs.google.com, drive.google.com, doc-00-1k-sheets.googleusercontent.com | Samet onayıyla eklendi |
| drive.usercontent.google.com (Drive dosya indirme) | ❌ | HEIC/MOV indirmek için eklenmeli |
| help.etsy.com | ✅ | Resmî yardım makaleleri (API ile) okunuyor |
| www.etsy.com | ⚠️ izinli ama bot koruması (DataDome) yanıtı | Aşılmaz; Claude in Chrome üzerinden okunur |
| cdn.myikas.com | ✅ | Web görselleri indirildi |
| Etsy Open API v3 | ❌ | Uygulama anahtarı + OAuth gerekir; Samet kararı (Q-04) |
| Claude in Chrome | ✅ ÇALIŞIYOR (2026-12-10, Samet PC — Windows, Claude masaüstü) | Mağaza ZipJewelryDesign (zipjewelrydesign.etsy.com), Shop Manager oturumu açık. İlk keşif salt okuma yapıldı. |
| Google Drive bağlayıcısı | ✅ bağlı | Dosya indirme çalışıyor (**10 MB sınırı** — videolar inmez). Kaynak dosyalarda canEdit/canTrash/canMove=false. |
| Google Sheets bağlayıcısı | ✅ bağlı | Yazma yalnız sarı işaretleme (D-020): repeatCell backgroundColor, A–Z |
| ChatGPT | ✅ Chrome'da chatgpt.com, "Zip Silver" (Plus) hesabı girişli (2026-12-11) | Yalnız **Chat** modu, görsel üretimi. Görsel indirme: sayfadaki blob görseli JS `fetch → a[download]` ile `Downloads/`'a, sonra ürün klasörüne taşı. Ücretli API yok. |
| Etsy API | ✅ Seller App onaylı, OAuth tamam (D-032, 2026-12-12); araç automation/scripts/etsy_api.py |
| GitHub | ✅ Samet PC: pull + push (GCM, cihaz koduyla giriş 2026-12-10; varsayılan tarayıcı Edge) · github.com/zipsilveretsy-netizen/zip-jewelry-agency (private) | Yeni oturumda depo seçilerek açılır; medya .gitignore'da |
| Python 3.12.8 + Pillow, openpyxl, pillow-heif | ✅ Samet PC (2026-12-11): `C:\Users\Administrator\tools\python312` (embeddable, MSI kurulum uygulama sanal AppData yüzünden çalışmadı), kullanıcı PATH + PYTHONUTF8=1 · ffmpeg 8.1 ✅ `C:\Users\Administrator\tools\ffmpeg\bin` (sha256 doğrulandı) · matplotlib (yalnız DejaVu fontları için) | sheet_scan, price_match, fx_rate, task_lock, info_card test edildi |
| Playwright + Chromium | ✅ | Ekran görüntüsü / görsel kontrol |
| Zamanlı görevler | ✅ altyapı mevcut (bulut scheduled tasks) | HİÇBİRİ etkin değil (D-002) |

Güvenlik: Şifre, çerez, API anahtarı, ödeme bilgisi bu depoya yazılmaz. Gerekirse ortamın "network secrets" özelliği kullanılır.
| OpenCV (opencv-python-headless 4.x) | ✅ Python312 | `automation/scripts/visual/cutout.py` (GrabCut ürün kesimi, yalnız alfa) |
| Pinterest | ✅ `zipsilveretsy` (Samet açtı 2026-12-11), Chrome'da girişli; toplu CSV: tr.pinterest.com/settings/bulk-create-pins. Şifre dosyada yok. |
