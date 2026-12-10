# INFO_CARD_SPEC — Bilgi kartı tasarım sistemi
Kaynak: ZIP-03 prompt §14. Kart metinleri **asla üretken YZ ile yazdırılmaz**; `automation/scripts/visual/info_card.py` (Pillow) veya Canva/Figma.

Durum: **Marka fontu/renk paleti ONAYSIZ.** `info_card.py` içindeki stil yalnız TASLAK ÖNERİDİR (Samet onayı olmadan kalıcı standart değildir).
- Taslak öneri: koyu kömür zemin (#151515) + sıcak fildişi metin (#EDE6DA) + ince antik altın çizgi (#B8995A); başlık serif (DejaVu Serif — sistemde mevcut, geçici), gövde sans.
- Kurallar: premium serif başlık, okunabilir gövde, bol boşluk, minimal grafik, yüksek kontrast, mobilde okunur, gereksiz ikon yok.
- Veri: kartlar yalnız `products/<slug>/04_PRODUCT_DATA/product.json` içinden beslenir → Etsy açıklamasıyla aynı sayılar.
- Eksik ölçü kartta gösterilmez. Ölçü okları yalnız doğrulanmış ölçüm noktasını gösterir.
