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
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        
        # 200 OK: El nombre estaba libre y lo tomamos temporalmente
        if response.status_code == 200:
            return True
        
        # 429 Too Many Requests: Estamos cambiando nombres muy rápido. 
        # No significa que esté ocupado, solo que necesitamos esperar.
        if response.status_code == 429:
            print(f"[ESPERA] Límite de velocidad alcanzado. Esperando 5s...")
            time.sleep(5)
            return False # Retornamos False para intentar otro nombre después de la pausa
        
        # 400 Bad Request: Error específico de validación
        if response.status_code == 400:
            data = response.json()
            msg = str(data.get("message", "")).lower()
            if "username_taken" in msg or "already taken" in msg:
                return False
            
        # Cualquier otro error (temporal o de red) lo tratamos como "no disponible" por ahora
        return False
            
    except Exception as e:
        # Si hay error de conexión, esperamos un poco y seguimos
        time.sleep(1)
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
        
        # Cada 100 intentos, mostramos un punto para saber que sigue vivo
        if counter % 100 == 0:
            print(".", end="", flush=True)
            
        if is_available:
            send_webhook_message(name)
            time.sleep(2) 
        else:
            # Si hubo un 429, ya esperó 5s dentro de la función.
            # Si fue otro error, esperamos un poco para no saturar.
            time.sleep(0.2)