import requests
import tkinter as tk
from tkinter import ttk

API_KEY = '7c36be4765fe27682ee214723556a50b'
URL = 'https://api.openweathermap.org/data/2.5/weather'
VALID_ICONS = {
    '01d', '02d', '03d', '04d', '09d', '10d', '11d', '13d', '50d',
    '01n', '02n', '03n', '04n', '09n', '10n', '11n', '13n', '50n'
}

def get_weather():
    city = entry_city.get().strip()
    if not city:
        temp_label.config(text='Пожалуйста, введите город.')
        icon_label.config(image="")
        return
    params = {
        'q': city,
        'appid': API_KEY,
        'units': 'metric',
        'lang': 'ru'
    }
    response = requests.get(URL, params=params)
    if response.status_code == 200:
        data = response.json()
        if ('main' in data and 'temp' in data['main'] and
                'weather' in data and data['weather']):
            temp = data['main']['temp']
            icon_code = data['weather'][0]['icon']
            temp_label.config(text=f'Температура: {temp} °C')
            if icon_code in VALID_ICONS:
                icon_path = f"resource/icons/{icon_code}.png"
                icon_image = tk.PhotoImage(file=icon_path)
                if icon_image:
                    icon_label.config(image=icon_image)
                    icon_label.image = icon_image
                else:
                    icon_label.config(text='Ошибка загрузки иконки')
            else:
                icon_label.config(text='Иконка недоступна')
        else:
            temp_label.config(text='Неверный формат данных')
            icon_label.config(image="")
    else:
        temp_label.config(text='Ошибка получения данных')
        icon_label.config(image="")

root = tk.Tk()
root.title('Погода')
root.geometry('300x250')

city_label = ttk.Label(root, text='Введите город:')
city_label.pack(pady=5)

entry_city = ttk.Entry(root)
entry_city.pack(pady=5)

get_weather_btn = ttk.Button(root, text='Получить погоду', command=get_weather)
get_weather_btn.pack(pady=10)

temp_label = ttk.Label(root, text='Температура')
temp_label.pack(pady=5)

icon_label = ttk.Label(root)
icon_label.pack(pady=5)

root.mainloop()
