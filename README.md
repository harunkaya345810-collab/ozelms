# Render Background Worker

Bu klasör Render.com üzerinde bir Background Worker olarak çalışması için hazırlandı.

## Gerekli ortam değişkenleri

- `PHONE`: 10 haneli Türk telefon numarası, `+90` olmadan. Örnek: `5051234567`
- `TARGET_PHONE`: alternatif olarak kullanılabilir.
- `CYCLE_DELAY_SECONDS`: her tam döngü arasında bekleme süresi (saniye). Varsayılan `5`.

## Başlatma komutu

Render panelinde `Start Command` olarak şunu kullanın:

```bash
python -u render/worker.py
```

## Gereken paketler

- `requests`
- `colorama`

Render, bu klasörde değil de root dizindeki `requirements.txt` dosyasını otomatik yükleyecektir.
