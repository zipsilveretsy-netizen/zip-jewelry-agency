# TOOLS_AND_ACCESS — Araç ve erişim durumu
Son kontrol: 2026-12-10 (Claude Code bulut oturumu)

| Araç / Bağlantı | Durum | Not |
|---|---|---|
| Claude Code (bulut konteyner) | ✅ | Geçici dosya sistemi — git'e bağlanmalı (Q-01) |
| Ağ izinleri (Default ortam) | ✅ zipjewelrydesign.com, docs.google.com, drive.google.com, doc-00-1k-sheets.googleusercontent.com | Samet onayıyla eklendi |
| cdn.myikas.com (site görselleri) | ❌ | Görsel indirme için eklenmeli |
| drive.usercontent.google.com (Drive dosya indirme) | ❌ | HEIC/MOV indirmek için eklenmeli |
| www.etsy.com / help.etsy.com | ❌ | Politika okumak için eklenebilir; Shop Manager için giriş gerekir → tarayıcı |
| Etsy Open API v3 | ❌ | Uygulama anahtarı + OAuth gerekir; Samet kararı (Q-04) |
| Claude in Chrome | ⏳ SEÇİLEN YÖNTEM (D-004) — bu bulut oturumunda YOK | Eklenti Samet'in Chrome'unda kurulu ve Claude Code/masaüstü uygulamasına bağlı olmalı; Etsy girişini Samet yapar. Bulut oturumuna bilgisayar bağlı değil. |
| Google Drive / Sheets bağlayıcısı | ❌ kurulu değil (2026-12-10 kontrol) | Samet claude.ai/customize/connectors'tan bağlamalı; bağlayıcılar yeni oturumda yüklenir. Drive dosya indirme ve Sheet sarı işaretleme için gerekli. |
| ChatGPT | ❌ | Erişim yok; promptlar elle aktarılacak |
| GitHub | ❌ oturum token'ı geçersiz | Samet claude.ai/connect-github ile bağlamalı (D-005) |
| Python3 + openpyxl | ✅ | sheet_scan.py |
| Playwright + Chromium | ✅ | Ekran görüntüsü / görsel kontrol |
| Zamanlı görevler | ✅ altyapı mevcut (bulut scheduled tasks) | HİÇBİRİ etkin değil (D-002) |

Güvenlik: Şifre, çerez, API anahtarı, ödeme bilgisi bu depoya yazılmaz. Gerekirse ortamın "network secrets" özelliği kullanılır.
