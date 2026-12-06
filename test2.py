import requests
from datetime import datetime

BOT_TOKEN = 
CHAT_ID = 

def send_lead_to_telegram(name, phone, car_model):
    text = (
        f"<b>🚗 Новая заявка на тест-драйв</b>\n\n"
        f"<b>Клиент:</b> {name}\n"
        f"<b>Телефон:</b> {phone}\n"
        f"<b>Модель:</b> {car_model}\n"
        f"<b>Время:</b> {datetime.now().strftime('%Y-%m-%d %H:%M')}"
    )
    
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": text,
        "parse_mode": "HTML"
    }
    
    try:
        resp = requests.post(url, json=payload, timeout=5)
        return resp.json().get("ok", False)
    except Exception as e:
        print(f"Ошибка: {e}")
        return False