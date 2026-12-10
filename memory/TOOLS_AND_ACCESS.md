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
| Claude in Chrome | ⏳ SEÇİLEN YÖNTEM (D-004) — bu bulut oturumunda YOK | Eklenti Samet'in Chrome'unda kurulu ve Claude Code/masaüstü uygulamasına bağlı olmalı; Etsy girişini Samet yapar. Bulut oturumuna bilgisayar bağlı değil. |
| Google Drive bağlayıcısı | ✅ bağlı | Dosya indirme çalışıyor (**10 MB sınırı** — videolar inmez). Kaynak dosyalarda canEdit/canTrash/canMove=false. |
| Google Sheets bağlayıcısı | ✅ bağlı | Yazma araçları mevcut ama Sheet'e yazma YASAK (sarı işaretleme yetkisi verilmedi) |
| ChatGPT | ❌ | Erişim yok; promptlar elle aktarılacak |
| GitHub | ✅ github.com/zipsilveretsy-netizen/zip-jewelry-agency (private), push çalışıyor | Yeni oturumda depo seçilerek açılır; medya .gitignore'da |
| Python3 + openpyxl | ✅ | sheet_scan.py |
| Playwright + Chromium | ✅ | Ekran görüntüsü / görsel kontrol |
| Zamanlı görevler | ✅ altyapı mevcut (bulut scheduled tasks) | HİÇBİRİ etkin değil (D-002) |

Güvenlik: Şifre, çerez, API anahtarı, ödeme bilgisi bu depoya yazılmaz. Gerekirse ortamın "network secrets" özelliği kullanılır.
