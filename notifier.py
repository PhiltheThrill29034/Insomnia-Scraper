from dotenv import load_dotenv
import os
import requests


load_dotenv()

CHAT_ID = os.getenv("CHAT_ID")
BOT = os.getenv("BOT_TOKEN")

def send_telegram(message: str) -> bool:

    if not CHAT_ID or not BOT:
        print("Missing CHAT_ID or BOT in .env")
        return False

    url = f"https://api.telegram.org/bot{BOT}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "disable_web_page_preview": False
    }

    try:
        response = requests.post(url, json = payload, timeout = 10)
        response.raise_for_status
        return True
    except requests.exceptions.RequestException as e:
        print(f"[TELEGRAM ERROR] {e}")
        return False

if __name__ == "__main__":
    send_telegram("Script works, message received. Let's go.")