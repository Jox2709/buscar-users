import requests
import random
import string
import time
import os

# Configuración
WEBHOOK_URL = os.getenv("WEBHOOK_URL", "")
BOT_TOKEN = os.getenv("BOT_TOKEN", "")

def generate_mixed_4char_name():
    """Genera un nombre de 4 caracteres con al menos una letra y un número."""
    chars_letters = string.ascii_lowercase
    chars_numbers = '0123456789'
    
    name_chars = [random.choice(chars_letters), random.choice(chars_numbers)]
    for _ in range(2):
        if random.random() < 0.5:
            name_chars.append(random.choice(chars_letters))
        else:
            name_chars.append(random.choice(chars_numbers))
        
    random.shuffle(name_chars)
    return ''.join(name_chars)

def check_availability_direct(username):
    """Verifica disponibilidad con un timeout estricto."""
    url = "https://discord.com/api/v9/users/@me/username"
    headers = {
        "Authorization": f"Bot {BOT_TOKEN}",
        "Content-Type": "application/json"
    }
    payload = {"username": username, "avatar": None}
    
    try:
        # Timeout de 3 segundos: si tarda más, lo tiramos
        response = requests.post(url, json=payload, headers=headers, timeout=3)
        
        if response.status_code == 200:
            return True
        
        if response.status_code == 429:
            time.sleep(2) # Espera corta por límite
            return False
            
        if response.status_code == 400:
            data = response.json()
            msg = str(data.get("message", "")).lower()
            if "username_taken" in msg or "already taken" in msg:
                return False
                
        return False
    except Exception:
        return False

def send_webhook_message(username):
    if not WEBHOOK_URL: return
    payload = {
        "embeds": [{
            "title": f"NOMBRE LIBRE: `{username}`",
            "description": "Nombre confirmado como libre.",
            "color": 3066993,
            "footer": {"text": "Bot Buscador Verificado"}
        }]
    }
    try:
        requests.post(WEBHOOK_URL, json=payload, timeout=5)
        print(f"[ENCONTRADO] -> {username}")
    except Exception as e:
        print(f"[Error Webhook] {e}")

if __name__ == "__main__":
    print("Iniciando buscador verificado...")
    counter = 0
    
    while True:
        name = generate_mixed_4char_name()
        is_available = check_availability_direct(name)
        counter += 1
        
        # Muestra progreso cada 10 intentos para saber que no está congelado
        if counter % 10 == 0:
            print(f"[{counter}] Probando: {name} | Disponible: {is_available}")
            
        if is_available:
            send_webhook_message(name)
            time.sleep(2) 
        else:
            time.sleep(0.1) # Muy rápido para intentar más nombres