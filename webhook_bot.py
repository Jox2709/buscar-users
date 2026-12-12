import requests
import random
import string
import time

# CONFIGURACIÓN
WEBHOOK_URL = "https://discord.com/api/webhooks/1581405750784299279/kL3F-wtdtzOQJzkYpqHgapAl2w_4Q27ISpu9Mz8gpV3dzII4f7hPC3MPKkUXAMVwk5OK" 
OWNER_ID = "899405578445684767"

def generate_4char_name():
    """Genera un nombre de 4 caracteres con letras minúsculas y números."""
    chars = string.ascii_lowercase + string.digits
    return ''.join(random.choice(chars) for _ in range(4))

def check_availability(username):
    """Verifica si el nombre de usuario ya existe en Discord usando una API pública."""
    # Usamos una API pública gratuita para buscar usuarios por nombre
    # Nota: Esta API devuelve resultados si el usuario EXISTE.
    url = f"https://discordlookup.com/api/v1/users/search?username={username}"
    
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            # Si la API devuelve datos, significa que el usuario YA EXISTE.
            # Si devuelve error o lista vacía, está disponible.
            if data and len(data) > 0:
                return False, "Ocupado"
            else:
                return True, "Disponible"
        else:
            # Si falla la consulta, asumimos que podría estar disponible o lo intentamos de nuevo
            return True, "Posible"
    except Exception:
        return True, "Error de red"

def send_webhook_message(username, status):
    color = 3066993 if status == "Disponible" else 15158332 # Verde o Rojo
    
    payload = {
        "content": f"<@{OWNER_ID}>",
        "embeds": [{
            "title": f"Nombre de Usuario: {username}",
            "description": f"**Estado:** `{status}`\n\nContinuando la búsqueda de usuarios…",
            "color": color,
            "footer": {
                "text": "Buscador de Disponibilidad v1.0"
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
        
        # Solo enviamos al webhook si está DISPONIBLE (o si quieres ver todos, quita el 'if')
        if is_available and status == "Disponible":
            send_webhook_message(name, status)
            # Opcional: Pausa más larga cuando encuentras uno bueno
            time.sleep(10) 
        else:
            # Si está ocupado, solo seguimos buscando sin saturar el canal
            pass
            
        time.sleep(1) # Pequeña pausa entre intentos