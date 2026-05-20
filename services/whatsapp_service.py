import requests
import os
from dotenv import load_dotenv

load_dotenv()

def send_wa(message):
    url = "https://api.fonnte.com/send"
    payload = {
        'target': os.getenv("WA_TARGET"),
        'message': message,
        'countryCode': '62'
    }
    headers = {
        'Authorization': os.getenv("WA_TOKEN")
    }
    
    try:
        response = requests.post(url, data=payload, headers=headers)
        return response.json()
    except Exception as e:
        return {"status": False, "reason": str(e)}