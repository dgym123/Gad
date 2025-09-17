#!/usr/bin/env python3
import telebot
import threading
import time
import logging
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from instagram_bot_silent import InstagramBotSilent
from proxy_manager import ProxyManager

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Token del bot
BOT_TOKEN = "8341346728:AAHI1dZi6qsn3F-cCtMeiE5bwwFbogeQF4Y"
bot = telebot.TeleBot(BOT_TOKEN)

# Diccionario para rastrear usuarios activos
active_users = {}

# Contador global de cuentas creadas
total_accounts_created = 0

# Instancia global del gestor de proxies
proxy_manager = ProxyManager()

def format_error_message(error_type, error_details):
    """Formatear mensajes de error según tipo"""
    if error_type == "api":
        return f"""𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
<a href='https://t.me/Os_cracking'>« 水 »</a> Ops hubo un error en la API intentalo de nuevo! <code>{error_details}</code>"""
    
    elif error_type == "temp_email":
        return f"""𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
<a href='https://t.me/Os_cracking'>« 水 »</a> Ops hubo un error en la API de Temp intentalo de nuevo! <code>{error_details}</code>"""
    
    else:
        return f"""𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
<a href='https://t.me/Os_cracking'>« 水 »</a> Ops hubo un error! <code>{error_details}</code>"""

def format_success_message(accounts_created, total_requested):
    """Formatear mensaje de éxito"""
    return f"""𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
<a href='https://t.me/Os_cracking'>« 水 »</a> Proceso completado!

Resultados:
Solicitadas: {total_requested}
Creadas: {accounts_created}
Exitosas: {accounts_created}/{total_requested}"""

def format_progress_message(current, total):
    """Formatear mensaje de progreso"""
    return f"""𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
<a href='https://t.me/Os_cracking'>« 水 »</a> Creando cuenta {current}/{total}...

Por favor espera, esto puede tomar unos minutos."""

def create_accounts_worker(chat_id, quantity):
    """Función worker para crear cuentas en segundo plano"""
    try:
        # Marcar usuario como ocupado
        active_users[chat_id] = True
        
        # Verificar si hay proxies disponibles
        proxy_stats = proxy_manager.get_proxy_stats()
        if proxy_stats['available_proxies'] == 0:
            no_proxy_msg = """𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
<a href='https://t.me/Os_cracking'>« 水 »</a> No hay proxies disponibles!

Debes cargar proxies con el comando:
<code>/px [URL_DE_PROXIES]</code>

𝗣𝗿𝗼𝘅𝗶𝗲𝘀 𝗱𝗶𝘀𝗽𝗼𝗻𝗶𝗯𝗹𝗲𝘀 » <code>0</code>"""
            bot.send_message(chat_id, no_proxy_msg, parse_mode='HTML')
            # Liberar usuario
            if chat_id in active_users:
                del active_users[chat_id]
            return
        
        # Crear instancia del bot de Instagram con proxy manager
        instagram_bot = InstagramBotSilent(proxy_manager=proxy_manager)
        successful_accounts = 0
        
        for i in range(quantity):
            # Enviar mensaje de progreso
            progress_msg = format_progress_message(i + 1, quantity)
            bot.send_message(chat_id, progress_msg, parse_mode='HTML')
            
            # Intentar crear cuenta con máximo 3 reintentos
            attempts = 0
            account_created = False
            
            while attempts < 3 and not account_created:
                attempts += 1
                try:
                    result = instagram_bot.create_account()
                    if result:
                        successful_accounts += 1
                        global total_accounts_created
                        total_accounts_created += 1
                        account_created = True
                    else:
                        if attempts < 3:
                            time.sleep(30)  # Esperar 30 segundos antes del siguiente intento
                        
                except Exception as e:
                    error_str = str(e).lower()
                    
                    # Detectar tipo de error
                    if "email" in error_str or "boomlify" in error_str or "temporal" in error_str:
                        if attempts >= 3:  # Solo enviar error si ya agotamos los intentos
                            error_msg = format_error_message("temp_email", f"Intento {attempts}/3 falló")
                            bot.send_message(chat_id, error_msg, parse_mode='HTML')
                    
                    elif "button" in error_str or "siguiente" in error_str or "element" in error_str or "selector" in error_str:
                        if attempts >= 3:
                            error_msg = format_error_message("api", f"Elemento no encontrado - Intento {attempts}/3")
                            bot.send_message(chat_id, error_msg, parse_mode='HTML')
                    
                    else:
                        if attempts >= 3:
                            error_msg = format_error_message("api", f"Error desconocido - Intento {attempts}/3")
                            bot.send_message(chat_id, error_msg, parse_mode='HTML')
                    
                    if attempts < 3:
                        time.sleep(30)  # Esperar antes del siguiente intento
            
            # Pausa entre cuentas (excepto la última)
            if i < quantity - 1:
                time.sleep(300)  # 5 minutos entre cuentas
        
        # Enviar mensaje de finalización
        success_msg = format_success_message(successful_accounts, quantity)
        bot.send_message(chat_id, success_msg, parse_mode='HTML')
        
    except Exception as e:
        error_msg = format_error_message("api", f"Error crítico: {str(e)[:100]}")
        bot.send_message(chat_id, error_msg, parse_mode='HTML')
    
    finally:
        # Liberar usuario
        if chat_id in active_users:
            del active_users[chat_id]

@bot.message_handler(commands=['start'])
def start_command(message):
    """Comando de inicio"""
    start_text = """<a href='https://t.me/Os_cracking'>« 水 »</a> 𝙃𝙚𝙡𝙡𝙤! 𝙒𝙚𝙡𝙘𝙤𝙢𝙚 𝙏𝙤 &lt;𝗬𝗵𝘄𝗮𝗰𝗵&gt;
- - - - - - - - - - - - - - - - - - - - - -
<code>"We are a developing project seeking to meet the highest expectations."</code>
- - - - - - - - - - - - - - - - - - - - - -
<a href='https://t.me/Os_cracking'>« 水 »</a> 𝗣𝗔𝗡𝗘𝗟 𝗗𝗘 𝗖𝗢𝗠𝗔𝗡𝗗𝗢𝗦: /cmds"""

    # Incluir la imagen en el texto como un enlace citado
    message_with_image = f'<a href="https://s8.ezgif.com/tmp/ezgif-877db0a655ba50.gif">&#8203;</a>{start_text}'

    # Crear botón DEVELOPER
    markup = InlineKeyboardMarkup()
    developer_button = InlineKeyboardButton("𝗗𝗘𝗩𝗘𝗟𝗢𝗣𝗘𝗥", url="https://t.me/so_rumiko")
    markup.add(developer_button)

    try:
        bot.send_message(message.chat.id, message_with_image, parse_mode='HTML', reply_markup=markup)
    except Exception as e:
        # Si falla, enviar solo el texto
        bot.send_message(message.chat.id, start_text, parse_mode='HTML', reply_markup=markup)
        logger.error(f"Error enviando mensaje con imagen en /start: {e}")

@bot.message_handler(commands=['yh'])
def create_accounts_command(message):
    chat_id = message.chat.id
    
    # Verificar si el usuario ya tiene un proceso activo
    if chat_id in active_users:
        busy_msg = """𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
<a href='https://t.me/Os_cracking'>« 水 »</a> Ya tienes un proceso activo. Espera a que termine."""
        bot.send_message(chat_id, busy_msg, parse_mode='HTML')
        return
    
    try:
        # Extraer cantidad del comando
        command_parts = message.text.split()
        
        if len(command_parts) != 2:
            help_msg = """𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
<a href='https://t.me/Os_cracking'>« 水 »</a> "<code>¡Formato incorrecto!</code>"

𝙐𝙨𝙤 » <code>/yh [cantidad]</code>
𝙀𝙟𝙚𝙢𝙥𝙡𝙤𝙨 » <code>/yh 3</code>"""
            bot.send_message(chat_id, help_msg, parse_mode='HTML')
            return
        
        quantity = int(command_parts[1])
        
        # Validar cantidad (1-5 máximo)
        if quantity < 1 or quantity > 5:
            limit_msg = """𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
<a href='https://t.me/Os_cracking'>« 水 »</a> La cantidad debe estar entre 1 y 5.

Ejemplo: /yh 3"""
            bot.send_message(chat_id, limit_msg, parse_mode='HTML')
            return
        
        # Mensaje de inicio
        start_msg = f"""𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
<a href='https://t.me/Os_cracking'>« 水 »</a> 𝙄𝙣𝙞𝙘𝙞𝙖𝙣𝙙𝙤 𝙘𝙧𝙚𝙖𝙘𝙞𝙤𝙣 𝙙𝙚 <code>{quantity}</code> 𝙘𝙪𝙚𝙣𝙩𝙖(𝙨)..."""
        
        bot.send_message(chat_id, start_msg, parse_mode='HTML')
        
        # Iniciar proceso en segundo plano
        worker_thread = threading.Thread(
            target=create_accounts_worker, 
            args=(chat_id, quantity)
        )
        worker_thread.daemon = True
        worker_thread.start()
        
    except ValueError:
        error_msg = """𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
<a href='https://t.me/Os_cracking'>« 水 »</a> Debes especificar un número válido.

Ejemplo: /yh 3"""
        bot.send_message(chat_id, error_msg, parse_mode='HTML')

@bot.message_handler(commands=['status'])
def status_command(message):
    chat_id = message.chat.id
    
    if chat_id in active_users:
        status_msg = """𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
<a href='https://t.me/Os_cracking'>« 水 »</a> Estado: Proceso activo

Creando cuentas en progreso..."""
    else:
        status_msg = """𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
<a href='https://t.me/Os_cracking'>« 水 »</a> Estado: Libre

Listo para crear cuentas."""
    
    bot.send_message(chat_id, status_msg, parse_mode='HTML')

@bot.message_handler(commands=['cmds'])
def cmds_command(message):
    """Comando de menú principal"""
    main_menu_text = """Newبوت 𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
𝙎𝙚𝙧𝙫𝙞𝙙𝙤𝙧  » 𝗢𝗻𝗹𝗶𝗻𝗲 

𝗕𝗶𝗲𝗻𝘃𝗲𝗻𝗶𝗱𝗼 / ¡𝘃𝗲𝗿𝘀𝗶𝗼𝗻 𝗯𝗲𝘁𝗮! 𝘃𝟭"""

    # Crear botones del menú principal
    markup = InlineKeyboardMarkup()
    
    # Primera fila: Progres | Info
    progres_btn = InlineKeyboardButton("𝗣𝗿𝗼𝗴𝗿𝗲𝘀", callback_data="menu_progres")
    info_btn = InlineKeyboardButton("𝗜𝗻𝗳𝗼", callback_data="menu_info")
    markup.row(progres_btn, info_btn)
    
    # Segunda fila: Instagram API (centrado)
    instagram_btn = InlineKeyboardButton("𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺 𝗔𝗣𝗜", callback_data="menu_instagram")
    markup.row(instagram_btn)

    # Enviar imagen con el mensaje
    try:
        with open('yhwach_image.png', 'rb') as photo:
            bot.send_photo(message.chat.id, photo, caption=main_menu_text, parse_mode='HTML', reply_markup=markup)
    except FileNotFoundError:
        # Si no encuentra la imagen, envía solo el texto
        bot.send_message(message.chat.id, main_menu_text, parse_mode='HTML', reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    """Manejar callbacks de botones"""
    try:
        if call.data == "menu_info":
            # Menú Info
            info_text = """Newبوت 𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
𝙏𝙚𝙢𝙥 » 𝗢𝗻𝗹𝗶𝗻𝗲 
----
𝙂𝙧𝙪𝙥𝙤 𝙘𝙝𝙖𝙩 » https://t.me/+CLip3v_iZ70zNmQ0
----
𝘾𝙧𝙚𝙖𝙙𝙤𝙧 » @so_rumiko"""

            markup = InlineKeyboardMarkup()
            back_btn = InlineKeyboardButton("«", callback_data="menu_main")
            markup.add(back_btn)
            
            bot.edit_message_caption(
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                caption=info_text,
                parse_mode='HTML',
                reply_markup=markup
            )

        elif call.data == "menu_instagram":
            # Menú Instagram API
            instagram_text = """Newبوت 𝘼𝙋𝙄  𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
𝘾𝙤𝙢𝙖𝙣𝙙𝙤 » <code>/yh</code>
𝗦𝘁𝗮𝘁𝘂𝘀 » 𝗢𝗻𝗹𝗶𝗻𝗲 / 𝗖𝗿𝗲𝗮𝗿 𝗰𝘂𝗲𝗻𝘁𝗮𝘀 𝟭/𝟱"""

            markup = InlineKeyboardMarkup()
            back_btn = InlineKeyboardButton("«", callback_data="menu_main")
            markup.add(back_btn)
            
            bot.edit_message_caption(
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                caption=instagram_text,
                parse_mode='HTML',
                reply_markup=markup
            )

        elif call.data == "menu_progres":
            # Menú Progreso
            global total_accounts_created
            proxy_stats = proxy_manager.get_proxy_stats()
            
            progres_text = f"""Newبوت 𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
𝘾𝙪𝙚𝙣𝙩𝙖𝙨 𝙘𝙧𝙚𝙖𝙙𝙖𝙨 » {total_accounts_created}

𝗣𝗿𝗼𝘅𝗶𝗲𝘀 𝗱𝗶𝘀𝗽𝗼𝗻𝗶𝗯𝗹𝗲𝘀 » {proxy_stats['available_proxies']}
𝗣𝗿𝗼𝘅𝗶𝗲𝘀 𝘁𝗼𝘁𝗮𝗹𝗲𝘀 » {proxy_stats['total_proxies']}"""

            if proxy_stats['available_proxies'] <= 5 and proxy_stats['available_proxies'] > 0:
                progres_text += f"\n\n⚠️ <b>ADVERTENCIA:</b> Quedan pocos proxies!"
            elif proxy_stats['available_proxies'] == 0:
                progres_text += f"\n\n🚫 <b>SIN PROXIES:</b> Usa /px para cargar"

            markup = InlineKeyboardMarkup()
            back_btn = InlineKeyboardButton("«", callback_data="menu_main")
            download_btn = InlineKeyboardButton("𝗗𝗲𝘀𝗰𝗮𝗿𝗴𝗮𝗿", callback_data="download_accounts")
            markup.row(back_btn, download_btn)
            
            bot.edit_message_caption(
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                caption=progres_text,
                parse_mode='HTML',
                reply_markup=markup
            )

        elif call.data == "menu_main":
            # Volver al menú principal
            main_menu_text = """Newبوت 𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
𝙎𝙚𝙧𝙫𝙞𝙙𝙤𝙧  » 𝗢𝗻𝗹𝗶𝗻𝗲 

𝗕𝗶𝗲𝗻𝘃𝗲𝗻𝗶𝗱𝗼 / ¡𝘃𝗲𝗿𝘀𝗶𝗼𝗻 𝗯𝗲𝘁𝗮! 𝘃𝟭"""

            markup = InlineKeyboardMarkup()
            progres_btn = InlineKeyboardButton("𝗣𝗿𝗼𝗴𝗿𝗲𝘀", callback_data="menu_progres")
            info_btn = InlineKeyboardButton("𝗜𝗻𝗳𝗼", callback_data="menu_info")
            markup.row(progres_btn, info_btn)
            
            instagram_btn = InlineKeyboardButton("𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺 𝗔𝗣𝗜", callback_data="menu_instagram")
            markup.row(instagram_btn)
            
            bot.edit_message_caption(
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                caption=main_menu_text,
                parse_mode='HTML',
                reply_markup=markup
            )

        elif call.data == "download_accounts":
            # Funcionalidad de descarga (placeholder)
            bot.answer_callback_query(call.id, "Función de descarga en desarrollo")

        # Responder al callback query
        bot.answer_callback_query(call.id)

    except Exception as e:
        logger.error(f"Error en callback query: {e}")
        bot.answer_callback_query(call.id, "Error procesando solicitud")

@bot.message_handler(commands=['px'])
def proxy_command(message):
    """Comando para agregar proxies desde URLs"""
    try:
        chat_id = message.chat.id
        text = message.text.strip()
        
        # Extraer URLs del mensaje
        lines = text.split('\n')
        urls = []
        
        for line in lines:
            line = line.strip()
            if line.startswith('/px'):
                # Primera línea con el comando
                url_part = line.replace('/px', '').strip()
                if url_part:
                    urls.append(url_part)
            elif line.startswith('http'):
                urls.append(line)
        
        if not urls:
            error_msg = """𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
<a href='https://t.me/Os_cracking'>« 水 »</a> "<code>Formato incorrecto!</code>"

𝙐𝙨𝙤 » <code>/px [URL]</code>
𝙀𝙟𝙚𝙢𝙥𝙡𝙤 » <code>/px https://proxy.webshare.io/api/...</code>

Puedes agregar hasta 20 URLs, una por línea."""
            bot.send_message(chat_id, error_msg, parse_mode='HTML')
            return
        
        # Limitar a 20 URLs máximo
        if len(urls) > 20:
            urls = urls[:20]
        
        # Mensaje de carga
        loading_msg = """𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
<a href='https://t.me/Os_cracking'>« 水 »</a> Descargando proxies...

Procesando <code>{}</code> URLs""".format(len(urls))
        
        bot.send_message(chat_id, loading_msg, parse_mode='HTML')
        
        # Descargar y agregar proxies
        result = proxy_manager.add_proxies_from_urls(urls)
        
        # Mensaje de resultado
        if result['total_added'] > 0:
            success_msg = """𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
<a href='https://t.me/Os_cracking'>« 水 »</a> Proxies cargados exitosamente!

𝗣𝗿𝗼𝘅𝗶𝗲𝘀 𝗮𝗴𝗿𝗲𝗴𝗮𝗱𝗼𝘀 » <code>{}</code>
𝗧𝗼𝘁𝗮𝗹 𝗱𝗶𝘀𝗽𝗼𝗻𝗶𝗯𝗹𝗲𝘀 » <code>{}</code>
𝗨𝘀𝗼𝘀 𝗽𝗼𝗿 𝗜𝗣 » <code>5</code>""".format(
                result['total_added'],
                result['available_proxies']
            )
            
            if result['failed_urls']:
                success_msg += f"\n\n⚠️ URLs fallidas: <code>{len(result['failed_urls'])}</code>"
        else:
            error_msg = """𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
<a href='https://t.me/Os_cracking'>« 水 »</a> Error al cargar proxies!

No se pudieron descargar proxies válidos.
Verifica que las URLs sean correctas."""
            bot.send_message(chat_id, error_msg, parse_mode='HTML')
            return
        
        bot.send_message(chat_id, success_msg, parse_mode='HTML')
        
    except Exception as e:
        chat_id = message.chat.id
        error_msg = """𝗬𝗵𝘄𝗮𝗰𝗵 𝗜𝗻𝘀𝘁𝗮𝗴𝗿𝗮𝗺
---------------------
<a href='https://t.me/Os_cracking'>« 水 »</a> Error procesando proxies!

<code>{}</code>""".format(str(e)[:100])
        bot.send_message(chat_id, error_msg, parse_mode='HTML')

if __name__ == "__main__":
    bot.polling(none_stop=True)