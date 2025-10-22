import webview
import requests
import json

# Diyanet Metodu
METOD = 10


def get_prayer_times(city, country, method=METOD):
    if hasattr(city, '__class__') and 'Api' in str(type(city)):
        temp_city = country
        temp_country = method
        city = temp_city
        country = temp_country
        method = METOD
    
    city = str(city).strip() if city else ""
    country = str(country).strip() if country else ""
    
    if not city or not country:
        return None, "Şehir ve ülke alanları boş olamaz."
    
    city = city.title()
    country = country.title()
    
    url = "https://api.aladhan.com/v1/timingsByCity"
    params = {
        "city": city,
        "country": country, 
        "method": method
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        
        if response.status_code == 400:
            try:
                error_data = response.json()
                error_msg = error_data.get('data', {}).get('error', 'Bilinmeyen hata')
                return None, f"API Hatası: {error_msg}. Şehir: '{city}', Ülke: '{country}'"
            except:
                return None, f"HTTP 400 Hatası: Geçersiz parametreler. Şehir: '{city}', Ülke: '{country}'. Lütfen şehir ve ülke adlarını İngilizce olarak girin."
        
        response.raise_for_status()
        data = response.json()

        if data['code'] == 200:
            return data['data'], None
        else:
            return None, data.get('status', 'Bilinmeyen API hatası')

    except requests.exceptions.HTTPError as errh:
        return None, f"Http Hatası: {errh}"
    except requests.exceptions.ConnectionError:
        return None, "Bağlantı Hatası: İnternetinizi kontrol edin."
    except requests.exceptions.Timeout:
        return None, "Zaman Aşımı: Sunucu yanıt vermedi."
    except Exception as e:
        return None, f"Bilinmeyen bir hata oluştu: {str(e)}"


if __name__ == '__main__':
    api = type('Api', (object,), {
        'get_prayer_times': get_prayer_times
    })

    window = webview.create_window(
        'Ezan Vakti Uygulaması',
        'index.html',
        js_api=api(),
        width=450,
        height=550,
        resizable=False
    )

    webview.start(debug=True)