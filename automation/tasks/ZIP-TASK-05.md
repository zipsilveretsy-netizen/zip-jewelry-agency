# ZIP-TASK-05 — Customer Message Monitoring (00:00 / 08:00 / 20:00, sıra #1)
Sorumlu: ZIP-10. **Gönderim YOK** (Samet manuel gönderir).
1. Etsy Messages: `private/customer/MESSAGE_STATE.json`'daki son görülen mesaj kimliklerinden yeni olanlar.
2. Konuşma geçmişi, ilgili sipariş/ürün, dil, sınıf: GENERAL QUESTION, PRODUCT QUESTION, RING SIZE, MATERIAL QUESTION, GOLD PLATING, CUSTOM ORDER, SOLID GOLD REQUEST, ORDER STATUS, SHIPPING QUESTION, DELIVERY ISSUE, RETURN REQUEST, REFUND REQUEST, COMPLAINT, CRISIS.
3. Müşterinin dilinde cevap taslağı (sıcak, özgün, doğrulanmamış vaat/iade/indirim/teslim garantisi yok; mikro altın gerçek altın gibi sunulmaz; imza "Zip Jewelry") + Türkçe özet.
4. Kayıt: `private/customer/CUSTOMER_MESSAGE_DRAFTS.md` (tam rapor formatı, Durum: MANUEL CEVAP BEKLİYOR, kritikler en üstte). Ortak `memory/CUSTOMER_MESSAGE_DRAFTS.md`'ye yalnız sayılar + anonim kimlik.
