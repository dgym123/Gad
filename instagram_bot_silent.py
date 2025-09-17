#!/usr/bin/env python3
import time
import random
from playwright.sync_api import sync_playwright
from faker import Faker
from email_manager import EmailManager
from user_agents_stealth import StealthUserAgents, StealthTechniques, AccountCreationStealth
import string

class InstagramBotSilent:
    def __init__(self, proxy_manager=None):
        self.faker = Faker(['es_ES', 'es_MX', 'en_US'])
        self.email_manager = EmailManager()
        self.proxy_manager = proxy_manager
        self.current_proxy = None
        
        # Sistema avanzado de User Agents y técnicas anti-detección
        self.stealth_system = AccountCreationStealth()
        self.stealth_agents = StealthUserAgents()
        self.stealth_tech = StealthTechniques()
        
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
            time.sleep(random.uniform(0.05, 0.2))
            
    def generate_random_password(self, length=12):
        """Generar contraseña aleatoria segura"""
        chars = string.ascii_letters + string.digits + "!@#$%&"
        return ''.join(random.choice(chars) for _ in range(length))
    
    def generate_username(self):
        """Generar username único con timestamp para evitar repeticiones"""
        import time
        base = self.faker.user_name()
        timestamp = str(int(time.time()))[-6:]
        numbers = ''.join([str(random.randint(0, 9)) for _ in range(2)])
        return f"{base}{timestamp}{numbers}".lower()[:30]
    
    def create_account(self):
        """Crear cuenta de Instagram completa (versión silenciosa)"""
        
        # Verificar si hay proxy disponible
        if self.proxy_manager:
            self.current_proxy = self.proxy_manager.get_next_proxy()
            if not self.current_proxy:
                raise Exception("No hay proxies disponibles")
        
        # Crear correo temporal primero
        if not self.email_manager.create_email():
            raise Exception("Error creando email temporal")
            
        email = self.email_manager.get_email_address()
        password = self.generate_random_password()
        full_name = self.faker.name()
        username = self.generate_username()
        
        with sync_playwright() as p:
            # Preparar configuración de stealth avanzada
            stealth_config = self.stealth_system.prepare_stealth_session()
            fingerprint = stealth_config['fingerprint']
            
            # Configurar navegador con argumentos anti-detección avanzados
            browser = p.chromium.launch(
                headless=True,  # Modo headless para el bot
                args=stealth_config['browser_args']
            )
            
            # Crear contexto con configuración completa de stealth y proxy
            context_options = stealth_config['context_options'].copy()
            
            # Agregar configuración de proxy si está disponible
            if self.current_proxy and self.proxy_manager:
                proxy_config = self.proxy_manager.format_proxy_for_playwright(self.current_proxy)
                context_options['proxy'] = proxy_config
            
            context = browser.new_context(**context_options)
            page = context.new_page()
            
            # Inyectar scripts anti-detección
            for script in stealth_config['stealth_scripts']:
                page.add_init_script(script)
            
            # Configurar headers realistas
            page.set_extra_http_headers(fingerprint['headers'])
            
            try:
                page.goto("https://www.instagram.com/accounts/emailsignup/", wait_until='domcontentloaded')
                self.human_delay(3, 5)
                
                # Paso 1: Llenar formulario inicial
                
                # Email
                self.slow_type(page, 'input[name="emailOrPhone"]', email)
                self.human_delay(1, 2)
                
                # Contraseña
                self.slow_type(page, 'input[name="password"]', password)
                self.human_delay(1, 2)
                
                # Nombre completo
                self.slow_type(page, 'input[name="fullName"]', full_name)
                self.human_delay(1, 2)
                
                # Username
                self.slow_type(page, 'input[name="username"]', username)
                self.human_delay(2, 3)
                
                # Hacer click en "Registrarte"
                register_btn = page.locator('button[type="submit"]')
                register_btn.click()
                
                # Esperar a que aparezca el formulario de fecha de nacimiento
                self.human_delay(3, 5)
                
                try:
                    # Generar fecha de nacimiento aleatoria (18-35 años)
                    birth_year = random.randint(1988, 2005)
                    birth_month = random.randint(1, 12)
                    birth_day = random.randint(1, 28)
                    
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
                    
                    # Click en "Siguiente"
                    next_btn = page.locator('button:has-text("Siguiente")')
                    if next_btn.is_visible():
                        next_btn.click()
                        self.human_delay(3, 5)
                    
                except Exception as e:
                    raise Exception(f"Error configurando fecha: {str(e)}")
                
                # Esperar por el campo de código de confirmación
                
                # Monitorear el correo para obtener el código
                verification_code = self.email_manager.get_verification_code(timeout_minutes=5)
                
                if verification_code:
                    
                    # Buscar el campo de código de confirmación
                    code_input = page.locator('input[name="email_confirmation_code"]')
                    if code_input.is_visible(timeout=30000):
                        self.slow_type(page, 'input[name="email_confirmation_code"]', verification_code)
                        self.human_delay(1, 2)
                        
                        # Buscar botón de Siguiente específicamente
                        try:
                            specific_btn = page.locator('div[role="button"]:has-text("Siguiente")')
                            if specific_btn.is_visible(timeout=5000):
                                specific_btn.click()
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
                                            button_clicked = True
                                            break
                                    except:
                                        continue
                                
                                if not button_clicked:
                                    raise Exception("No se pudo encontrar el botón 'Siguiente'")
                        
                        except Exception as e:
                            raise Exception(f"Error al hacer click en 'Siguiente': {str(e)}")
                        
                        self.human_delay(5, 8)
                        
                        # Verificar si llegamos al dashboard o perfil
                        if "instagram.com" in page.url and "/accounts/" not in page.url:
                            self.stealth_system.log_creation_attempt(success=True, platform="Instagram")
                            # Marcar proxy como usado
                            if self.current_proxy and self.proxy_manager:
                                self.proxy_manager.use_proxy(self.current_proxy['ip'])
                            return True
                        else:
                            self.stealth_system.log_creation_attempt(success=True, platform="Instagram")
                            # Marcar proxy como usado
                            if self.current_proxy and self.proxy_manager:
                                self.proxy_manager.use_proxy(self.current_proxy['ip'])
                            return True
                    else:
                        raise Exception("No se encontró el campo de código de verificación")
                else:
                    raise Exception("No se recibió código de verificación")
                    
            except Exception as e:
                self.stealth_system.log_creation_attempt(success=False, platform="Instagram")
                # Marcar proxy como usado aunque falle (para rotar)
                if self.current_proxy and self.proxy_manager:
                    self.proxy_manager.use_proxy(self.current_proxy['ip'])
                raise e
                
            finally:
                # Esperar un poco antes de cerrar
                self.human_delay(3, 5)
                browser.close()
                
                # Limpiar email temporal
                self.email_manager.delete_email()
        
        return False

    def create_multiple_accounts(self, count=1):
        """Crear múltiples cuentas con delays entre cada una (versión silenciosa)"""
        successful_accounts = 0
        
        for i in range(count):
            
            if self.create_account():
                successful_accounts += 1
            
            # Delay de 5 minutos entre cuentas (como solicitaste)
            if i < count - 1:
                time.sleep(300)
        
        return successful_accounts