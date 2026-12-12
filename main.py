import requests
import random
import string
import time
import os

# Configuración desde Secrets
WEBHOOK_URL = os.getenv("WEBHOOK_URL", "")
OWNER_ID = os.getenv("OWNER_ID", "0")
BOT_TOKEN = os.getenv("BOT_TOKEN", "")

def generate_4char_name():
    """Genera un nombre de exactamente 4 caracteres mezclando letras y números."""
    # Usamos letras minúsculas y dígitos del 0 al 9
    chars = string.ascii_lowercase + string.digits
    return ''.join(random.choice(chars) for _ in range(4))

def check_username_availability(username):
    """Verifica si un nombre está disponible intentando registrarlo en la API."""
    url = "https://discord.com/api/v9/users/@me/username"
    
    headers = {
        "Authorization": f"Bot {BOT_TOKEN}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "username": username,
        "avatar": None
    }
    
    try:
        # Intentamos "tomar" el nombre temporalmente
        response = requests.post(url, json=payload, headers=headers, timeout=3)
        
        if response.status_code == 200:
            # Si responde 200, el nombre estaba libre y lo tomamos
            return True
        else:
            # Si hay error, probablemente ya existe o hay un problema de rate limit
            return False
            
    except Exception:
        return True

def send_webhook_message(username):
    if not WEBHOOK_URL or OWNER_ID == "0":
        print("[FALLO] Faltan variables de entorno.")
        return

    payload = {
        "content": f"<@{OWNER_ID}> ¡Nombre de 4 caracteres encontrado!",
        "embeds": [{
            "title": f"NOMBRE LIBRE: {username}",
            "description": f"**Combinación:** Letra/Número mixto.\n\nContinuando búsqueda...",
            "color": 3066993,
            "footer": {"text": "Bot Buscador 4-Char"}
        }]
    }
    
    try:
        requests.post(WEBHOOK_URL, json=payload, timeout=5)
        print(f"[ENCONTRADO] -> {username}")
    except Exception as e:
        print(f"[Error Webhook] {e}")

if __name__ == "__main__":
    print("Iniciando buscador de nombres de 4 caracteres...")
    
    while True:
        name = generate_4char_name()
        is_available = check_username_availability(name)
        
        if is_available:
            send_webhook_message(name)
            time.sleep(2) 
        else:
            pass
            
        time.sleep(0.1) # Pausa mínima entre intentos