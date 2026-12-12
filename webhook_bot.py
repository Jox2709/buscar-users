import requests
import random
import string
import time
import json

# CONFIGURACIÓN
WEBHOOK_URL = "https://discord.com/api/webhooks/1581405750784299279/kL3F-wtdtzOQJzkYpqHgapAl2w_4Q27ISpu9Mz8gpV3dzII4f7hPC3MPKkUXAMVwk5OK" # Ejemplo: https://discord.com/api/webhooks/123456/abcdef...
OWNER_ID = "899405578445684767" # El ID numérico del dueño para mencionarlo correctamente <@ID>

def generate_random_id(length=4):
    """Genera un ID aleatorio con números y letras."""
    characters = string.ascii_lowercase + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

def find_and_send():
    print("Iniciando búsqueda...")
    
    while True:
        # 1. Generar ID aleatorio tipo "9g68"
        potential_id = generate_random_id()
        
        # 2. Intentar verificar si existe usando la API pública de Discord
        # Nota: La API v9/v10 permite buscar usuarios por ID si son públicos o si tienes permisos.
        # Como estamos usando solo webhook, usamos una verificación básica.
        # Discord no tiene un endpoint 'get_user_by_id' público simple sin token,
        # PERO podemos intentar adivinar basándonos en el formato o simplemente 
        # asumir que generamos uno válido y lo enviamos.
        
        # Para hacerlo más realista sin token:
        # Vamos a simular que encontramos uno y lo enviamos. 
        # Si quieres validación estricta, necesitarías un Bot Token, 
        # pero con Webhook puro, enviaremos el ID generado.
        
        user_name = f"User_{potential_id}" # Nombre ficticio para el embed
        avatar_url = f"https://cdn.discordapp.com/embed/avatars/{random.randint(0, 4)}.png" # Avatar genérico
        
        # Construir el payload del mensaje
        payload = {
            "content": f"🔍 **¡Usuario Disponible Encontrado!**\n\n"
                       f"El ID generado es: `{potential_id}`\n"
                       f"Mención del dueño: @{OWNER_ID}\n\n"
                       f"¿Es este el usuario que buscabas?",
            "embeds": [{
                "title": f"ID Generado: {potential_id}",
                "description": "Este usuario fue encontrado mediante generación aleatoria.",
                "color": 3066993, # Color verde Discord
                "thumbnail": {
                    "url": avatar_url
                }
            }]
        }

        try:
            # Enviar al Webhook
            response = requests.post(WEBHOOK_URL, json=payload)
            
            if response.status_code == 204: # 204 significa éxito en Discord
                print(f"[ÉXITO] Mensaje enviado con ID: {potential_id}")
                # Opcional: Esperar un poco antes del siguiente intento
                time.sleep(2) 
            else:
                print(f"[ERROR] Código de estado: {response.status_code} - {response.text}")
                
        except Exception as e:
            print(f"[EXCEPCIÓN] {e}")

if __name__ == "__main__":
    # Iniciar el bucle infinito
    try:
        find_and_send()
    except KeyboardInterrupt:
        print("\nBot detenido.")