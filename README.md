# Ezan Vakti Uygulaması

Bu proje, Aladhan API'sini kullanarak namaz vakitlerini gösteren bir Python uygulamasıdır.

## Özellikler

- **3 farklı arayüz seçeneği:**
  - `ezanvakti.py` - Konsol tabanlı basit uygulama
  - `app_gui.py` - Tkinter GUI uygulaması
  - `app_hybrid.py` - Webview tabanlı modern arayüz

- **API Entegrasyonu:** Aladhan API'si ile gerçek zamanlı namaz vakitleri
- **Diyanet Metodu:** Türkiye Diyanet İşleri Başkanlığı hesaplama metodu
- **Çoklu Şehir Desteği:** Dünya genelinde şehir ve ülke seçimi

## Kurulum

1. Gerekli kütüphaneleri yükleyin:
```bash
pip install requests webview
```

2. Uygulamayı çalıştırın:
```bash
# Konsol uygulaması
python ezanvakti.py

# GUI uygulaması
python app_gui.py

# Webview uygulaması
python app_hybrid.py
```

## Kullanım

### Konsol Uygulaması (ezanvakti.py)
- Dosyadaki `SEHIR` ve `ULKE` değişkenlerini değiştirin
- Uygulamayı çalıştırın

### GUI Uygulaması (app_gui.py)
- Şehir ve ülke alanlarını doldurun
- "Vakitleri Getir" butonuna tıklayın

### Webview Uygulaması (app_hybrid.py)
- Modern web tabanlı arayüz
- Şehir ve ülke girişi
- Gerçek zamanlı namaz vakitleri

## API Bilgileri

- **API:** Aladhan API (https://api.aladhan.com)
- **Metod:** Diyanet İşleri Başkanlığı (ID: 10)
- **Format:** JSON

## Gereksinimler

- Python 3.6+
- requests
- tkinter (Python ile birlikte gelir)
- webview

## Lisans

Bu proje açık kaynak kodludur.
