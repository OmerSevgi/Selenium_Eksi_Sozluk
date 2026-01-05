# Ekşi Sözlük Formula 1 Başlığı Kazıyıcı (Scraper)

Bu Python betiği, Selenium kullanarak Ekşi Sözlük'teki "Formula 1" başlığından rastgele sayfalardaki girdileri çeker ve bunları bir metin dosyasına kaydeder.

## Kurulum

1.  Bu repoyu klonlayın (bu işlem için önce bir Git deposu oluşturmanız ve uzak bir depoya atmanız gerekir).
2.  Gerekli Python kütüphanelerini kurun:
    ```bash
    pip install -r requirements.txt
    ```
3.  Sisteminizde [ChromeDriver](https://chromedriver.chromium.org/downloads)'ın kurulu ve PATH'e ekli olduğundan emin olun.

## Çalıştırma

Betiği çalıştırmak için aşağıdaki komutu kullanın:
```bash
python eksi_sozluk.py
```
Çıktı, `eksi_f1_sozluk.txt` dosyasına kaydedilecektir.
