import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import requests
import json

METOD = 10

def get_prayer_times(city, country, method):
    url = "http://api.aladhan.com/v1/timingsByCity"
    params = {
        "city": city,
        "country": country,
        "method": method
    }

    try:
        response = requests.get(url, params=params, timeout=10)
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
    except requests.exceptions.RequestException as err:
        return None, f"Bir Hata Oluştu: {err}"
    except json.JSONDecodeError:
        return None, "API'den gelen veri okunamadı."


def on_fetch_button_click():
    city = city_var.get()
    country = country_var.get()

    if not city or not country:
        messagebox.showwarning("Eksik Bilgi", "Lütfen Şehir ve Ülke alanlarını doldurun.")
        return

    status_var.set(f"{city}, {country} için vakitler alınıyor...")
    date_label.config(text="")
    times_label.config(text="")
    root.update_idletasks()

    data, error = get_prayer_times(city, country, METOD)

    if error:
        status_var.set("Hata oluştu.")
        messagebox.showerror("Hata", error)
    elif data:
        status_var.set("Vakitler başarıyla alındı.")

        timings = data['timings']
        date_readable = data['date']['readable']
        hijri_date = data['date']['hijri']['date']

        date_label.config(text=f"Tarih: {date_readable}  (Hicri: {hijri_date})")

        vakitler_listesi = {
            "İmsak": timings['Imsak'],
            "Sabah": timings['Fajr'],
            "Güneş": timings['Sunrise'],
            "Öğle": timings['Dhuhr'],
            "İkindi": timings['Asr'],
            "Akşam": timings['Maghrib'],
            "Yatsı": timings['Isha']
        }

        times_text = ""
        for isim, saat in vakitler_listesi.items():
            times_text += f"{isim:<7}: {saat}\n"

        times_label.config(text=times_text)


root = tk.Tk()
root.title("Ezan Vakti Uygulaması")
root.geometry("400x550")
root.resizable(False, False)

style = ttk.Style()
style.theme_use('clam')

main_frame = ttk.Frame(root, padding="15")
main_frame.pack(fill="both", expand=True)

input_frame = ttk.LabelFrame(main_frame, text="Bilgi Girişi", padding="10")
input_frame.pack(fill="x", pady=10)

ttk.Label(input_frame, text="Şehir:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
city_var = tk.StringVar(value="Ankara")
city_entry = ttk.Entry(input_frame, textvariable=city_var, width=30)
city_entry.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(input_frame, text="Ülke:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
country_var = tk.StringVar(value="Turkey")
country_entry = ttk.Entry(input_frame, textvariable=country_var, width=30)
country_entry.grid(row=1, column=1, padx=5, pady=5)

fetch_button = ttk.Button(main_frame, text="Vakitleri Getir", command=on_fetch_button_click)
fetch_button.pack(pady=10, fill="x", ipady=5)

results_frame = ttk.LabelFrame(main_frame, text="Namaz Vakitleri", padding="10")
results_frame.pack(fill="both", expand=True)

date_label = ttk.Label(results_frame, text="", font=("Helvetica", 11, "bold"))
date_label.pack(anchor="center", pady=5)

ttk.Separator(results_frame, orient='horizontal').pack(fill='x', pady=5)

times_label = ttk.Label(results_frame, text="Lütfen şehir ve ülke girip butona basın.",
                        font=("Courier", 14), justify="left")
times_label.pack(anchor="w", padx=20, pady=10)

status_var = tk.StringVar(value="Hazır.")
status_bar = ttk.Label(root, textvariable=status_var, relief="sunken", anchor="w", padding=5)
status_bar.pack(side="bottom", fill="x")

root.mainloop()