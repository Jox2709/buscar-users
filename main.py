import requests
import random
import string
import time
import os

# Configuración desde Secrets
WEBHOOK_URL = os.getenv("WEBHOOK_URL", "")
OWNER_ID = os.getenv("OWNER_ID", "0")

def generate_4char_name():
    """Genera un nombre de 4 caracteres aleatorio."""
    chars = string.ascii_lowercase + string.digits
    return ''.join(random.choice(chars) for _ in range(4))

def check_availability(username):
    """Verifica disponibilidad con timeout para evitar que el bot se trabe."""
    url = f"https://discordlookup.com/api/v1/users/search?username={username}"
    
    try:
        # Timeout de 5 segundos. Si tarda más, asume que está libre o salta.
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            # Si la API devuelve datos, significa que YA EXISTE (Ocupado)
            if data and len(data) > 0:
                return False # Ocupado
            else:
                return True  # Disponible (API respondió vacío)
        else:
            return True # Si hay error de API, asumimos que puede ser disponible para seguir buscando
    except Exception:
        return True # Si hay error de red, seguimos buscando

def send_webhook_message(username):
    if not WEBHOOK_URL or OWNER_ID == "0":
        print("[FALLO] Faltan variables de entorno.")
        return

    payload = {
        "content": f"<@{OWNER_ID}> ¡Nuevo nombre disponible!",
        "embeds": [{
            "title": f"NOMBRE ENCONTRADO: {username}",
            "description": f"El nombre `{username}` está libre.\n\nContinuando búsqueda...",
            "color": 3066993,
            "footer": {"text": "Bot Buscador v2 - Activo"}
        }]
    }
    
    try:
        requests.post(WEBHOOK_URL, json=payload, timeout=5)
        print(f"[ENCONTRADO] -> {username}")
    except Exception as e:
        print(f"[Error Webhook] {e}")

if __name__ == "__main__":
    print("Iniciando buscador... (Esperando respuestas de la API)")
    
    while True:
        name = generate_4char_name()
        print(f"[BUSCANDO] Probando: {name} ...")
        
        is_available = check_availability(name)
        
        if is_available:
            send_webhook_message(name)
            # Pausa un poco para no saturar
            time.sleep(2) 
        else:
            # Si está ocupado, solo imprime que lo probó y sigue
            pass
            
        # Pequeña pausa entre intentos para ser amable con la API
        time.sleep(0.5)