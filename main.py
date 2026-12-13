import requests
import random
import string
import time
import os

# Configuración desde Secrets
WEBHOOK_URL = os.getenv("WEBHOOK_URL", "")
BOT_TOKEN = os.getenv("BOT_TOKEN", "")

def generate_mixed_4char_name():
    """Genera un nombre de 4 caracteres con al menos una letra y un número."""
    chars_letters = string.ascii_lowercase
    chars_numbers = '0123456789'
    
    # Aseguramos que haya al menos uno de cada
    name_chars = [random.choice(chars_letters), random.choice(chars_numbers)]
    
    # Rellenamos los otros dos caracteres aleatoriamente
    for _ in range(2):
        if random.random() < 0.5:
            name_chars.append(random.choice(chars_letters))
        else:
            name_chars.append(random.choice(chars_numbers))
        
    # Mezclamos los caracteres
    random.shuffle(name_chars)
    return ''.join(name_chars)

def check_availability_direct(username):
    """Verifica disponibilidad intentando cambiar el nombre del bot a ese valor."""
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
        response = requests.post(url, json=payload, headers=headers, timeout=5)
        
        # Si devuelve 200, el nombre estaba libre y lo tomamos.
        if response.status_code == 200:
            return True
        
        # Si devuelve 400, verificamos si es porque ya existe o por otro motivo.
        if response.status_code == 400:
            data = response.json()
            # Discord devuelve un error específico si el nombre ya está tomado
            if "username_taken" in str(data.get("message", "")).lower():
                return False
            
        # Otros errores (como límites de cambio rápido) se consideran como "no disponible temporalmente"
        # pero no necesariamente "ocupado". Para ser precisos, solo retornamos True si fue 200.
        return False
            
    except Exception:
        return False

def send_webhook_message(username):
    if not WEBHOOK_URL:
        print("[FALLO] Faltan variables de entorno.")
        return

    formatted_username = f"`{username}`"

    payload = {
        "embeds": [{
            "title": f"NOMBRE LIBRE: {formatted_username}",
            "description": f"Este nombre mixto de 4 caracteres está confirmado como libre.\n\nContinuando búsqueda...",
            "color": 3066993,
            "footer": {"text": "Bot Buscador Verificado"}
        }]
    }
    
    try:
        requests.post(WEBHOOK_URL, json=payload, timeout=5)
        print(f"[VERIFICADO] -> {username}")
    except Exception as e:
        print(f"[Error Webhook] {e}")

if __name__ == "__main__":
    print("Iniciando buscador verificado...")
    
    while True:
        name = generate_mixed_4char_name()
        is_available = check_availability_direct(name)
        
        if is_available:
            send_webhook_message(name)
            time.sleep(2) 
        else:
            pass
            
        time.sleep(0.1)