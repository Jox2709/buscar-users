import requests
import random
import string
import time

# CONFIGURACIÓN
WEBHOOK_URL = "PEGA_AQUI_TU_URL_DE_WEBHOOK" 
OWNER_ID = "TU_ID_NUMERICO_DEL_DUEÑO"  # Ejemplo: 123456789012345678

def generate_random_id(length=4):
    """Genera un ID aleatorio de 4 dígitos/letras."""
    characters = string.ascii_lowercase + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

def send_webhook_message(user_id):
    payload = {
        # Aquí está el cambio clave: <@ID> en lugar de @ID
        "content": f"<@{OWNER_ID}>", 
        
        "embeds": [{
            "title": "Usuario Disponible",
            "description": f"**User:** `{user_id}`\n\nContinuando la búsqueda de usuarios…",
            "color": 3066993, # Verde
            "footer": {
                "text": "Buscador Automático v2.0"
            }
        }]
    }
    
    try:
        response = requests.post(WEBHOOK_URL, json=payload)
        if response.status_code == 204:
            print(f"[ÉXITO] Enviado: {user_id}")
        else:
            print(f"[ERROR] Código: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"[EXCEPCIÓN] {e}")

if __name__ == "__main__":
    print("Iniciando buscador...")
    while True:
        user_id = generate_random_id()
        send_webhook_message(user_id)
        time.sleep(5) # Espera 5 segundos entre cada búsqueda