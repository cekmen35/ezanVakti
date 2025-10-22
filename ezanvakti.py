import requests
import json
from datetime import datetime

SEHIR = "Ankara"
ULKE = "Turkey"
METOD = 10

def get_prayer_times(city, country, method):
    url = "http://api.aladhan.com/v1/timingsByCity"
    params = {
        "city": city,
        "country": country,
        "method": method
    }

    print(f"{city}, {country} için namaz vakitleri alınıyor...\n")

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()

        if data['code'] == 200:
            return data['data']
        else:
            print(f"API'den veri alınırken bir hata oluştu: {data['status']}")
            return None

    except requests.exceptions.HTTPError as errh:
        print(f"Http Hatası: {errh}")
    except requests.exceptions.ConnectionError as errc:
        print(f"Bağlantı Hatası: {errc}")
    except requests.exceptions.Timeout as errt:
        print(f"Zaman Aşımı Hatası: {errt}")
    except requests.exceptions.RequestException as err:
        print(f"Bir Hata Oluştu: {err}")
    except json.JSONDecodeError:
        print("API'den gelen veri (JSON) çözümlenemedi.")

    return None

def display_times(data):
    if data is None:
        return

    timings = data['timings']
    date_readable = data['date']['readable']
    hijri_date = data['date']['hijri']['date']

    print("-----------------------------------------")
    print(f"Tarih: {date_readable} (Hicri: {hijri_date})")
    print("-----------------------------------------")

    vakitler = {
        "İmsak": timings['Imsak'],
        "Sabah": timings['Fajr'],
        "Güneş": timings['Sunrise'],
        "Öğle": timings['Dhuhr'],
        "İkindi": timings['Asr'],
        "Akşam": timings['Maghrib'],
        "Yatsı": timings['Isha']
    }

    for isim, saat in vakitler.items():
        print(f"{isim:<7}: {saat}")

    print("-----------------------------------------")

if __name__ == "__main__":
    prayer_data = get_prayer_times(SEHIR, ULKE, METOD)
    if prayer_data:
        display_times(prayer_data)