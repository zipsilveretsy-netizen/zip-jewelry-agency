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
| Claude in Chrome / Computer use | ❌ bu oturumda | Samet'in bilgisayarı bağlanırsa Etsy Shop Manager üzerinden çalışılabilir |
| Google Drive / Sheets MCP bağlayıcısı | ❌ (claude.ai'de bağlı connector yok) | Sarı işaretleme yazma yetkisi için gerekecek |
| ChatGPT | ❌ | Erişim yok; promptlar elle aktarılacak |
| Python3 + openpyxl | ✅ | sheet_scan.py |
| Playwright + Chromium | ✅ | Ekran görüntüsü / görsel kontrol |
| Zamanlı görevler | ✅ altyapı mevcut (bulut scheduled tasks) | HİÇBİRİ etkin değil (D-002) |

Güvenlik: Şifre, çerez, API anahtarı, ödeme bilgisi bu depoya yazılmaz. Gerekirse ortamın "network secrets" özelliği kullanılır.
