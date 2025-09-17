import time
import random
from playwright.sync_api import sync_playwright
from faker import Faker
from email_manager import EmailManager
from user_agents_stealth import StealthUserAgents, StealthTechniques, AccountCreationStealth
import string

class InstagramBot:
    def __init__(self):
        self.faker = Faker(['es_ES', 'es_MX', 'en_US'])  # Mezclamos idiomas para más naturalidad
        self.email_manager = EmailManager()
        
        # Sistema avanzado de User Agents y técnicas anti-detección
        self.stealth_system = AccountCreationStealth()
        self.stealth_agents = StealthUserAgents()
        self.stealth_tech = StealthTechniques()
        
        print("🔒 Sistema de stealth cargado con 400+ User Agents")
        print("🛡️ Técnicas anti-detección avanzadas activadas")
        
    def human_delay(self, min_seconds=1.0, max_seconds=3.0):
        """Delay aleatorio para simular comportamiento humano (usando stealth)"""
        self.stealth_tech.human_delay(min_seconds, max_seconds)
        
    def slow_type(self, page, selector, text):
        """Escribir de forma humana con delays aleatorios"""
        element = page.locator(selector)
        element.click()
        self.human_delay(0.5, 1)
        
        # Limpiar campo primero
        page.keyboard.press('Control+a')
        self.human_delay(0.2, 0.5)
        
        # Escribir letra por letra con delays aleatorios
        for char in text:
            page.keyboard.type(char)
            time.sleep(random.uniform(0.05, 0.2))  # Delay muy pequeño entre teclas
            
    def generate_random_password(self, length=12):
        """Generar contraseña aleatoria segura"""
        chars = string.ascii_letters + string.digits + "!@#$%&"
        return ''.join(random.choice(chars) for _ in range(length))
    
    def generate_username(self):
        """Generar username único con timestamp para evitar repeticiones"""
        import time
        base = self.faker.user_name()
        timestamp = str(int(time.time()))[-6:]  # Últimos 6 dígitos del timestamp
        numbers = ''.join([str(random.randint(0, 9)) for _ in range(2)])
        return f"{base}{timestamp}{numbers}".lower()[:30]  # Instagram limita a 30 caracteres
    
    def create_account(self):
        """Crear cuenta de Instagram completa"""
        print("🚀 Iniciando creación de cuenta de Instagram...")
        
        # Crear correo temporal primero
        if not self.email_manager.create_email():
            print("❌ Error creando email temporal")
            return False
            
        email = self.email_manager.get_email_address()
        password = self.generate_random_password()
        full_name = self.faker.name()
        username = self.generate_username()
        
        print(f"📧 Email: {email}")
        print(f"👤 Nombre: {full_name}")
        print(f"🆔 Username: {username}")
        print(f"🔐 Password: {password}")
        
        with sync_playwright() as p:
            # Preparar configuración de stealth avanzada
            stealth_config = self.stealth_system.prepare_stealth_session()
            fingerprint = stealth_config['fingerprint']
            
            print(f"🎭 User Agent: {fingerprint['user_agent'][:60]}...")
            print(f"🖥️ Viewport: {fingerprint['viewport']}")
            print(f"🌍 Idioma/Zona: {fingerprint['language']} / {fingerprint['timezone']}")
            
            # Configurar navegador con argumentos anti-detección avanzados
            browser = p.chromium.launch(
                headless=False,  # Navegador visible
                args=stealth_config['browser_args']
            )
            
            # Crear contexto con configuración completa de stealth
            context = browser.new_context(**stealth_config['context_options'])
            page = context.new_page()
            
            # Inyectar scripts anti-detección
            for script in stealth_config['stealth_scripts']:
                page.add_init_script(script)
            
            # Configurar headers realistas
            page.set_extra_http_headers(fingerprint['headers'])
            
            try:
                print("🌐 Navegando a Instagram...")
                page.goto("https://www.instagram.com/accounts/emailsignup/", wait_until='domcontentloaded')
                self.human_delay(3, 5)  # Esperar que cargue completamente
                
                # Paso 1: Llenar formulario inicial
                print("📝 Llenando formulario de registro...")
                
                # Email
                print("✍️ Ingresando email...")
                self.slow_type(page, 'input[name="emailOrPhone"]', email)
                self.human_delay(1, 2)
                
                # Contraseña
                print("🔐 Ingresando contraseña...")
                self.slow_type(page, 'input[name="password"]', password)
                self.human_delay(1, 2)
                
                # Nombre completo
                print("👤 Ingresando nombre completo...")
                self.slow_type(page, 'input[name="fullName"]', full_name)
                self.human_delay(1, 2)
                
                # Username
                print("🆔 Ingresando username...")
                self.slow_type(page, 'input[name="username"]', username)
                self.human_delay(2, 3)
                
                # Hacer click en "Registrarte"
                print("🔘 Haciendo click en Registrarte...")
                register_btn = page.locator('button[type="submit"]')
                register_btn.click()
                
                # Esperar a que aparezca el formulario de fecha de nacimiento
                self.human_delay(3, 5)
                print("📅 Configurando fecha de nacimiento...")
                
                try:
                    # Generar fecha de nacimiento aleatoria (18-35 años)
                    birth_year = random.randint(1988, 2005)
                    birth_month = random.randint(1, 12)
                    birth_day = random.randint(1, 28)  # Evitar problemas con febrero
                    
                    # Seleccionar mes
                    month_select = page.locator('select[title="Mes:"]')
                    if month_select.is_visible():
                        month_select.select_option(str(birth_month))
                        self.human_delay(0.5, 1)
                    
                    # Seleccionar día
                    day_select = page.locator('select[title="Día:"]')
                    if day_select.is_visible():
                        day_select.select_option(str(birth_day))
                        self.human_delay(0.5, 1)
                    
                    # Seleccionar año
                    year_select = page.locator('select[title="Año:"]')
                    if year_select.is_visible():
                        year_select.select_option(str(birth_year))
                        self.human_delay(1, 2)
                    
                    print(f"📅 Fecha configurada: {birth_day}/{birth_month}/{birth_year}")
                    
                    # Click en "Siguiente"
                    next_btn = page.locator('button:has-text("Siguiente")')
                    if next_btn.is_visible():
                        next_btn.click()
                        print("➡️ Haciendo click en Siguiente...")
                        self.human_delay(3, 5)
                    
                except Exception as e:
                    print(f"⚠️ Error configurando fecha: {e}")
                
                # Esperar por el campo de código de confirmación
                print("📧 Esperando código de verificación por email...")
                
                # Monitorear el correo para obtener el código
                verification_code = self.email_manager.get_verification_code(timeout_minutes=5)
                
                if verification_code:
                    print(f"🎯 Código recibido: {verification_code}")
                    
                    # Buscar el campo de código de confirmación
                    code_input = page.locator('input[name="email_confirmation_code"]')
                    if code_input.is_visible(timeout=30000):  # Esperar 30 segundos
                        print("✍️ Ingresando código de verificación...")
                        self.slow_type(page, 'input[name="email_confirmation_code"]', verification_code)
                        self.human_delay(1, 2)
                        
                        # Buscar botón de Siguiente específicamente
                        print("🔘 Buscando botón 'Siguiente'...")
                        
                        # Primero intentar con el selector específico que proporcionaste
                        try:
                            specific_btn = page.locator('div[role="button"]:has-text("Siguiente")')
                            if specific_btn.is_visible(timeout=5000):
                                specific_btn.click()
                                print("✅ Click en 'Siguiente' exitoso!")
                            else:
                                # Intentar con otros selectores alternativos
                                confirm_buttons = [
                                    'button:has-text("Siguiente")',
                                    '[role="button"]:has-text("Siguiente")',
                                    'button:has-text("Confirmar")',
                                    'button[type="submit"]',
                                    'button:has-text("Continuar")'
                                ]
                                
                                button_clicked = False
                                for button_selector in confirm_buttons:
                                    try:
                                        confirm_btn = page.locator(button_selector)
                                        if confirm_btn.is_visible(timeout=3000):
                                            confirm_btn.click()
                                            print(f"✅ Click exitoso con selector: {button_selector}")
                                            button_clicked = True
                                            break
                                    except:
                                        continue
                                
                                if not button_clicked:
                                    print("⚠️ No se pudo encontrar el botón 'Siguiente'")
                        
                        except Exception as e:
                            print(f"⚠️ Error al hacer click en 'Siguiente': {e}")
                        
                        self.human_delay(5, 8)
                        
                        # Verificar si llegamos al dashboard o perfil
                        if "instagram.com" in page.url and "/accounts/" not in page.url:
                            print("🎉 ¡Cuenta creada exitosamente!")
                            print(f"✅ Cuenta activa: {username}")
                            self.stealth_system.log_creation_attempt(success=True, platform="Instagram")
                            return True
                        else:
                            print("⚠️ Cuenta creada pero puede necesitar pasos adicionales")
                            self.stealth_system.log_creation_attempt(success=True, platform="Instagram")
                            return True
                    else:
                        print("❌ No se encontró el campo de código de verificación")
                        return False
                else:
                    print("❌ No se recibió código de verificación")
                    return False
                    
            except Exception as e:
                print(f"❌ Error durante el proceso: {e}")
                self.stealth_system.log_creation_attempt(success=False, platform="Instagram")
                return False
                
            finally:
                # Esperar un poco antes de cerrar
                self.human_delay(3, 5)
                browser.close()
                
                # Limpiar email temporal
                self.email_manager.delete_email()
        
        return False

    def create_multiple_accounts(self, count=1):
        """Crear múltiples cuentas con delays entre cada una"""
        successful_accounts = 0
        
        for i in range(count):
            print(f"\n{'='*50}")
            print(f"🔄 Creando cuenta {i+1} de {count}")
            print(f"{'='*50}")
            
            if self.create_account():
                successful_accounts += 1
                print(f"✅ Cuenta {i+1} creada exitosamente")
            else:
                print(f"❌ Error creando cuenta {i+1}")
            
            # Delay de 5 minutos entre cuentas (como solicitaste)
            if i < count - 1:  # No esperar después de la última cuenta
                print(f"⏱️ Esperando 5 minutos antes de crear la siguiente cuenta...")
                time.sleep(300)  # 300 segundos = 5 minutos
        
        print(f"\n🏁 Proceso completado: {successful_accounts}/{count} cuentas creadas exitosamente")
        return successful_accounts

if __name__ == "__main__":
    bot = InstagramBot()
    
    # Crear una cuenta de prueba
    print("🤖 Instagram Bot - Creador de Cuentas Automatizado")
    print("🔒 Modo incógnito activado")
    print("🎭 User agent aleatorio activado")
    print("⏱️ Delays humanos activados")
    print("📧 Sistema de correos temporales activado")
    
    # Puedes cambiar el número de cuentas aquí
    num_accounts = 1
    bot.create_multiple_accounts(num_accounts)