# INFO_CARD_SPEC — Bilgi kartı tasarım sistemi
Kaynak: ZIP-03 prompt §14. Kart metinleri **asla üretken YZ ile yazdırılmaz**; `automation/scripts/visual/info_card.py` (Pillow) veya Canva/Figma.

Durum: **ONAYLI STİL (D-014)** — Samet'in mevcut kartlarından çıkarıldı: `brand/visual/reference/` (RING_SIZE_GUIDE, CHAIN_LENGTH_GUIDE, CHOOSE_YOUR_CHAIN).
- Zemin #0E0D0F · başlık krem #EEE6DE serif (DejaVu Serif) · üst marka satırı + alt başlık altın #D0B479 sans büyük harf · ince altın ayraç/çerçeve #78684C · not metni gri #AAA5A0.
- Yerleşim: üstte "ZIP JEWELRY", büyük serif başlık, altın alt başlık, ince ayraç; altta gri not + altın "Message us on Etsy" satırı.
- Kart türleri (`info_card.py`): details · story · ring_size · chain_length · bracelet_size · order_care · production · care.
- Font: DejaVu Serif/Sans kalıcı (D-015). Stil referans görsellerdeki gibi kalır.
- CHOOSE YOUR CHAIN kartı gerçek zincir fotoğrafı ister (referanstaki görseller düşük çözünürlüklü) → Q-32.
- Kurallar: premium serif başlık, okunabilir gövde, bol boşluk, minimal grafik, yüksek kontrast, mobilde okunur, gereksiz ikon yok.
- Veri: kartlar yalnız `products/<slug>/04_PRODUCT_DATA/product.json` içinden beslenir → Etsy açıklamasıyla aynı sayılar.
- Eksik ölçü kartta gösterilmez. Ölçü okları yalnız doğrulanmış ölçüm noktasını gösterir.
