import requests
import random
import string
import time
import os # Importamos esta librería

# Leemos las variables de entorno con un valor por defecto si no existen
WEBHOOK_URL = os.getenv("WEBHOOK_URL", "")
OWNER_ID = os.getenv("OWNER_ID", "0")

def generate_4char_name():
    """Genera un nombre de 4 caracteres con letras minúsculas y números."""
    chars = string.ascii_lowercase + string.digits
    return ''.join(random.choice(chars) for _ in range(4))

def check_availability(username):
    """Verifica si el nombre de usuario ya existe en Discord usando una API pública."""
    url = f"https://discordlookup.com/api/v1/users/search?username={username}"
    
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data and len(data) > 0:
                return False, "Ocupado"
            else:
                return True, "Disponible"
        else:
            return True, "Posible"
    except Exception:
        return True, "Error de red"

def send_webhook_message(username, status):
    # Validamos que tengamos URL e ID antes de enviar
    if not WEBHOOK_URL or OWNER_ID == "0":
        print("[ADVERTENCIA] Faltan las variables de entorno OWNER_ID o WEBHOOK_URL")
        return

    color = 3066993 if status == "Disponible" else 15158332 
    
    payload = {
        "content": f"<@{OWNER_ID}>",
        "embeds": [{
            "title": f"Nombre de Usuario: {username}",
            "description": f"**Estado:** `{status}`\n\nContinuando la búsqueda de usuarios…",
            "color": color,
            "footer": {
                "text": "Buscador de Disponibilidad v1.0 - Secreto Activo"
            }
        }]
    }
    
    try:
        response = requests.post(WEBHOOK_URL, json=payload)
        if response.status_code == 204:
            print(f"[ÉXITO] Verificado: {username} -> {status}")
        else:
            print(f"[ERROR Webhook] {response.status_code}")
    except Exception as e:
        print(f"[EXCEPCIÓN] {e}")

if __name__ == "__main__":
    print("Iniciando búsqueda de nombres disponibles...")
    while True:
        name = generate_4char_name()
        is_available, status = check_availability(name)
        
        if is_available and status == "Disponible":
            send_webhook_message(name, status)
            time.sleep(10) 
        else:
            pass
            
        time.sleep(1)