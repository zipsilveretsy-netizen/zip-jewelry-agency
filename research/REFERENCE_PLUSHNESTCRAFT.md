# PlushNestCraft Ekip Claude Prompt Paketi — inceleme ve Zip Jewelry'ye aktarım
Kaynak: `brand/reference/PlushNestCraft_Ekip_Claude_Promptlari.pdf` (8 sayfa, 6 Aralık 2026). İnceleme: 2026-12-10.

## TAŞINANLAR
| PDF kuralı | Zip Jewelry karşılığı |
|---|---|
| Prompt 0 "önce oku, sonra yap, hedefte doğrula, kısa rapor" | CLAUDE.md §7–8 |
| Etsy hız kuralı (tek sekme, 20 sn, 30 düzenleme/60 sayfa, 429'da dur) | policies/ETSY_SPEED_RULES.md |
| Kilit dosyası, 2 saat bayat kilit kuralı | policies/ETSY_LIVE_LOCK.md + task_lock.py (çok bilgisayar için git ile paylaşılır) |
| Onay sınırları (yayın, fiyat, indirim, reklam, iade, düşük yıldız, satan ilana dokunmama, silme) | CLAUDE.md §4, APPROVAL_QUEUE, departman yasakları |
| Kriz kuralı (gönderme, taslak, KIRMIZI, telefona bildirim) | ZIP-10 + ileride PushNotification |
| Bağımsız kontrol: "üretici OK dedi kanıt değildir" | ZIP-05, KONTROL.md |
| Taslak yükleme: şablon kopyala, eski alanları temizle, "Save as draft", yeniden açıp doğrula, ASLA Publish | ZIP-06, LISTING_PIPELINE aşama 10 |
| Görsel = ürün %100 | Design Lock (master prompt §9) |
| YZ beyanı ilan açıklamasında | ETSY_POLICY.md §3.5 (metin Samet onayı bekliyor) |
| JSON .bak + .tmp + mv, işi parça parça kaydet | CLAUDE.md 11b, task_lock.py |
| Rapor 3–6 satır, son satır "Senden bekleyen:" | CLAUDE.md §8 |
| Ekip bölüşümü: zamanlı görevler ana makinede, ekip üretim/araştırma; Etsy'ye yalnız kilit boşken | TEAM_REGISTRY, MAC_SETUP |
| OpenAI API yasak (para çeker); görsel için ChatGPT web | CLAUDE.md 11 |
| Haftalık rapor yapısı (Prompt 10) | ZIP-12 |
| İndirim kuralları: bitiş günü dahil, çakışma, Truthful Advertising uyarısı | ZIP-11 (pasif) — Q-22 |
| Geçmiş hatalar listesi | memory/LESSONS_LEARNED.md |

## TAŞINMAYANLAR (dijital ürüne özgü)
PDF/kitap üretimi, 5 dil kitap, DMC/renk birleştirme, Pattern Keeper sembol kontrolü, göz eşitleme, kanaviçe ölçüsü, 16'lı set üretimi, Codex ile piksel çizim, kara liste aracı içeriği, "Digital Download" başlık kalıbı, hoş geldin/teşekkür hediye mesajları, yorum ricası akışı, stoğu 9'a çekme, Marketplace Insights iç API çağrısı (resmî olmayan uç nokta — master prompt §16 gereği kullanılmaz), mağazaya özel kişi adları.

## UYARLANACAKLAR (sonra)
- Prompt 1 (pazar araştırması) → ZIP-01: takı nişinde rakip fiyat/rozet analizi. Fiyat kuralı Zip için D-003 (Y×2), rakip ortalaması DEĞİL.
- Prompt 5–7 (günlük rutin, mesaj, yorum) → ZIP-10/12 zamanlı görevleri; hediye ve yorum ricası akışları Zip için ayrıca karar ister.
