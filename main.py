import requests
import random
import string
import time
import os

# Configuración desde Secrets
WEBHOOK_URL = os.getenv("WEBHOOK_URL", "")

def generate_4char_name():
    """Genera un nombre de exactamente 4 caracteres mezclando letras y números."""
    chars = string.ascii_lowercase + string.digits
    return ''.join(random.choice(chars) for _ in range(4))

def check_availability_via_api(username):
    """Verifica disponibilidad usando la API de discordlookup.com"""
    url = f"https://discordlookup.com/api/v1/users/search?username={username}"
    
    try:
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            
            # Si la lista está vacía, significa que el usuario NO existe -> DISPONIBLE
            if not data or len(data) == 0:
                return True
            else:
                # Si hay datos, ya existe -> OCUPADO
                return False
        else:
            return True
            
    except Exception:
        return True

def send_webhook_message(username):
    if not WEBHOOK_URL:
        print("[FALLO] Faltan variables de entorno.")
        return

    payload = {
        "content": None, # Ya no incluimos el content con la mención
        "embeds": [{
            "title": f"NOMBRE LIBRE: {username}",
            "description": f"Este nombre de 4 caracteres está disponible para registrarse.\n\nContinuando búsqueda...",
            "color": 3066993,
            "footer": {"text": "Bot Buscador HandleGrab Style"}
        }]
    }
    
    try:
        requests.post(WEBHOOK_URL, json=payload, timeout=5)
        print(f"[ENCONTRADO] -> {username}")
    except Exception as e:
        print(f"[Error Webhook] {e}")

if __name__ == "__main__":
    print("Iniciando buscador conectado a API de usuarios...")
    
    while True:
        name = generate_4char_name()
        is_available = check_availability_via_api(name)
        
        if is_available:
            send_webhook_message(name)
            time.sleep(2) 
        else:
            pass
            
        time.sleep(0.1) # Pausa rápida entre intentos