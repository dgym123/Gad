import requests
import time
import sys
import re

class EmailManager:
    def __init__(self):
        self.API_KEY = "api_4c37e8559cffb6df3a097118dfc3e9133d63359424f6bad263cc58f4be834eab"
        self.BASE_URL = "https://v1.boomlify.com"
        self.headers = {
            "X-API-Key": self.API_KEY,
            "Content-Type": "application/json"
        }
        self.mailbox = None
        self.mailbox_id = None
        self.email_address = None

    def create_email(self):
        """Crear un correo temporal"""
        try:
            print("🔄 Creando correo temporal...")
            response = requests.post(f"{self.BASE_URL}/api/v1/emails/create", headers=self.headers)
            
            if response.status_code not in [200, 201]:
                print(f"❌ Error al crear buzón: {response.status_code}")
                print(f"Respuesta: {response.text}")
                return False
            
            data = response.json()
            
            if "success" not in data or not data["success"] or "email" not in data:
                print("❌ Error: La respuesta de la API no contiene los campos esperados")
                print(f"Respuesta recibida: {data}")
                return False
            
            self.mailbox = data["email"]
            self.mailbox_id = self.mailbox["id"]
            self.email_address = self.mailbox["address"]
            print(f"✅ Correo temporal creado: {self.email_address}")
            return True
            
        except requests.exceptions.RequestException as e:
            print(f"❌ Error de conexión: {e}")
            return False
        except Exception as e:
            print(f"❌ Error inesperado: {e}")
            return False

    def get_verification_code(self, timeout_minutes=10):
        """Obtener el código de verificación del correo"""
        print(f"📧 Monitoreando correo: {self.email_address}")
        print("🔄 Esperando código de verificación...")
        
        start_time = time.time()
        message_count = 0
        
        while time.time() - start_time < (timeout_minutes * 60):
            try:
                response = requests.get(f"{self.BASE_URL}/api/v1/emails/{self.mailbox_id}/messages", headers=self.headers)
                
                if response.status_code == 200:
                    data = response.json()
                    
                    if "messages" in data:
                        messages = data["messages"]
                        
                        # Verificar si hay mensajes nuevos
                        if len(messages) > message_count:
                            for msg in messages[message_count:]:
                                print(f"\n📧 NUEVO MENSAJE:")
                                subject = msg.get('subject', 'Sin asunto')
                                content = msg.get('body', msg.get('content', 'Sin contenido'))
                                
                                print(f"De: {msg.get('from', 'Remitente desconocido')}")
                                print(f"Asunto: {subject}")
                                print(f"Contenido: {content}")
                                print("-" * 40)
                                
                                # Buscar código de Instagram en el asunto
                                code_match = re.search(r'(\d{6})', subject)
                                if code_match and 'instagram' in subject.lower():
                                    code = code_match.group(1)
                                    print(f"🎯 CÓDIGO DE VERIFICACIÓN ENCONTRADO: {code}")
                                    return code
                                
                                # Buscar en el contenido también
                                code_match = re.search(r'(\d{6})', content)
                                if code_match:
                                    code = code_match.group(1)
                                    print(f"🎯 CÓDIGO DE VERIFICACIÓN ENCONTRADO EN CONTENIDO: {code}")
                                    return code
                            
                            message_count = len(messages)
                            
                elif response.status_code == 404:
                    print("⚠️ Buzón expirado")
                    break
                    
            except Exception as e:
                print(f"⚠️ Error al verificar mensajes: {e}")
                pass
            
            time.sleep(15)  # Revisar cada 15 segundos
        
        print("⏰ Tiempo de espera agotado para recibir el código")
        return None

    def delete_email(self):
        """Eliminar el buzón temporal"""
        if not self.mailbox_id:
            return True
            
        print("\n🗑️ Eliminando buzón temporal...")
        try:
            response = requests.delete(f"{self.BASE_URL}/api/v1/emails/{self.mailbox_id}", headers=self.headers)
            
            if response.status_code in [200, 204, 404]:
                print("✅ Buzón eliminado exitosamente")
                return True
            else:
                print(f"⚠️ Error al eliminar buzón: {response.status_code}")
                return False
                
        except requests.exceptions.RequestException as e:
            print(f"⚠️ Error de conexión al eliminar buzón: {e}")
            return False
        except Exception as e:
            print(f"⚠️ Error inesperado al eliminar buzón: {e}")
            return False

    def get_email_address(self):
        """Obtener la dirección de email actual"""
        return self.email_address

if __name__ == "__main__":
    # Prueba del sistema de correos
    email_manager = EmailManager()
    
    if email_manager.create_email():
        print(f"📧 Email creado: {email_manager.get_email_address()}")
        
        # Esperar por código de verificación
        code = email_manager.get_verification_code(10)
        if code:
            print(f"🎯 Código recibido: {code}")
        
        # Limpiar
        email_manager.delete_email()
        print("🏁 Proceso completado")