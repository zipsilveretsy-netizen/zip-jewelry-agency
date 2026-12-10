# WINDOWS 11 KURULUMU — Claude in Chrome ile Etsy operasyonu
Kaynak: code.claude.com/docs/en/chrome (kontrol: 2026-12-10). Mac adımları: `MAC_SETUP.md`.

1. **Google Chrome** (veya Microsoft Edge) kurulu ve açık olsun. Etsy'ye Samet kendi şifresiyle giriş yapar (Claude şifre girmez).
2. Chrome Web Store → **Claude in Chrome** eklentisi (sürüm ≥1.0.36) → claude.ai hesabınla giriş.
3. **Claude Code**'u Windows'a kur: Claude masaüstü uygulaması (Code sekmesi) veya Windows terminalinde (PowerShell) CLI. **WSL içinde çalıştırma** — Chrome bağlantısı WSL'de desteklenmiyor.
4. Giriş claude.ai hesabıyla olmalı; API anahtarı / `claude setup-token` ile girilirse Chrome bağlantısı kapalı kalır.
5. Depoyu klonla: `git clone https://github.com/zipsilveretsy-netizen/zip-jewelry-agency` → klasörde Claude Code'u başlat (CLI: `claude --chrome`).
6. Oturumda `/chrome` → durum "Connected" olmalı. Değilse "Reconnect extension", olmazsa Chrome + Claude Code'u yeniden başlat; aynı anda başka Claude Code oturumu Chrome'u kullanıyorsa kapat (Windows'ta EADDRINUSE hatası).
7. İlk görev (salt okuma): şablon ilan, mağaza bölümleri, iade/iptal politikası, Valkyrie mükerrer kontrolü — `policies/ETSY_SPEED_RULES.md` hız kurallarıyla.
