import tkinter as tk
from tkinter import messagebox
import requests
from datetime import datetime

# Словарь с городами (широта и долгота) важно
cities = {
    "москва": {"lat": 55.75, "lon": 37.62},
    "спб": {"lat": 59.93, "lon": 30.31},
    "лондон": {"lat": 51.51, "lon": -0.13},
    "нью-йорк": {"lat": 40.71, "lon": -74.01},
    "париж": {"lat": 48.86, "lon": 2.35},
    "берлин": {"lat": 52.52, "lon": 13.40},
    "токио": {"lat": 35.68, "lon": 139.76},
    "рим": {"lat": 41.90, "lon": 12.50},
    "пекин": {"lat": 39.90, "lon": 116.40},
    "киев": {"lat": 50.45, "lon": 30.52},
    "владивосток": {"lat": 43.12, "lon": 131.89},
    "хабаровск": {"lat": 48.48, "lon": 135.08},
    "уссурийск": {"lat": 43.80, "lon": 131.95},
}

def get_weather():
    """Получаем погоду для выбранного города"""
    city = city_entry.get().strip().lower()
    
    if not city or city == "введите город...":
        messagebox.showwarning("Ошибка", "Введите название города!")
        return
    
    if city not in cities:
        messagebox.showerror("Ошибка", f"Город '{city}' не найден!\n\nДоступные города:\n{', '.join(cities.keys())}")
        return
    
    # Берём координаты города
    lat = cities[city]["lat"]
    lon = cities[city]["lon"]
    
    # Запрашиваем погоду
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    
    try:
        # Показываем, что идёт загрузка
        temp_label.config(text="загрузка")
        window.update()
        
        # Запрос к API
        response = requests.get(url, timeout=5)
        data = response.json()
        
        # данные о погоде
        weather = data["current_weather"]
        temperature = weather["temperature"]
        windspeed = weather["windspeed"]
        weather_code = weather["weathercode"]
        
        # Расшифровка кода погоды
        weather_types = {
            0: "☀️ Солнечно",
            1: "🌤️ Малооблачно", 
            2: "⛅ Облачно",
            3: "☁️ Пасмурно",
            45: "🌫️ Туманно",
            51: "🌧️ Моросит",
            61: "🌧️ Дождь",
            71: "❄️ Снег",
            80: "🌧️ Ливень"
        }
        
        weather_text = weather_types.get(weather_code, "🌡️ Пасмурно")
        
        # Обновление интерфейса
        city_label.config(text=f"📍 {city.title()}")
        temp_label.config(text=f"{temperature:.0f}°C")
        desc_label.config(text=weather_text)
        wind_label.config(text=f"💨 Ветер: {windspeed:.0f} км/ч")
        time_label.config(text=f"🕐 {datetime.now().strftime('%H:%M:%S')}")
        
        # ССмена цвета температурыы
        if temperature > 25:
            temp_label.config(fg="orange")
        elif temperature < 0:
            temp_label.config(fg="cyan")
        else:
            temp_label.config(fg="#3498db")
            
    except requests.exceptions.ConnectionError:
        messagebox.showerror("Ошибка", "Нет интернета! Проверьте подключение.")
        temp_label.config(text="Ошибка")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Что-то пошло не так:\n{e}")
        temp_label.config(text="Ошибка")

# Создаём окно
window = tk.Tk()
window.title("Погода")
window.geometry("350x500")
window.configure(bg="#1a1a2e")

# Стили
bg_main = "#1a1a2e"
bg_card = "#16213e"
text_light = "#eeeeee"
accent = "#0f3460"

# Заголовок
title = tk.Label(window, text="🌤️ погода", 
                 font=("Arial", 18, "bold"), 
                 bg=bg_main, fg=text_light)
title.pack(pady=20)

# Поле ввода
city_entry = tk.Entry(window, font=("Arial", 14), 
                      bg=bg_card, fg=text_light,
                      insertbackground=text_light,
                      relief="flat", justify="center")
city_entry.pack(pady=10, padx=30, fill="x")
city_entry.insert(0, "введите город")

# Очистка поля
def clear_placeholder(event):
    if city_entry.get() == "введите город":
        city_entry.delete(0, tk.END)
        city_entry.config(fg=text_light)

city_entry.bind("<FocusIn>", clear_placeholder)

# Кнопка
btn = tk.Button(window, text="узнать погоду", 
                font=("Arial", 12, "bold"),
                bg=accent, fg=text_light,
                relief="flat", cursor="hand2",
                command=get_weather)
btn.pack(pady=10)

# Карточка с погодой
card = tk.Frame(window, bg=bg_card, relief="flat")
card.pack(pady=20, padx=20, fill="both", expand=True)

# Город
city_label = tk.Label(card, text="", 
                      font=("Arial", 14, "bold"),
                      bg=bg_card, fg=text_light)
city_label.pack(pady=15)

# Температура
temp_label = tk.Label(card, text="", 
                      font=("Arial", 50, "bold"),
                      bg=bg_card, fg=accent)
temp_label.pack(pady=10)

# Описание
desc_label = tk.Label(card, text="", 
                      font=("Arial", 14),
                      bg=bg_card, fg=text_light)
desc_label.pack(pady=10)

# Ветер
wind_label = tk.Label(card, text="", 
                      font=("Arial", 12),
                      bg=bg_card, fg=text_light)
wind_label.pack(pady=5)

# Время
time_label = tk.Label(card, text="", 
                      font=("Arial", 9),
                      bg=bg_card, fg="#666")
time_label.pack(pady=15)

# Подсказка снизу если че
hint_text = "Доступные города: " + ", ".join(cities.keys())
hint = tk.Label(window, text=hint_text, 
                font=("Arial", 8), bg=bg_main, fg="#666")
hint.pack(pady=10)

# Запускаем
window.mainloop()