#!/usr/bin/env python3
"""
Instagram Account Creator Bot
Script para crear cuentas de Instagram de forma automatizada
con comportamiento humano y medidas anti-detección
"""

from instagram_bot import InstagramBot
import sys

def main():
    print("🤖 Instagram Bot - Creador de Cuentas Automatizado")
    print("=" * 60)
    print("🔒 Modo incógnito: ACTIVADO")
    print("🎭 User agent aleatorio: ACTIVADO")
    print("⏱️ Delays humanos: ACTIVADO") 
    print("📧 Sistema de correos temporales: ACTIVADO")
    print("=" * 60)
    
    try:
        # Preguntar cuántas cuentas crear
        print("\n¿Cuántas cuentas deseas crear?")
        print("Nota: Habrá una pausa de 5 minutos entre cada cuenta")
        
        try:
            num_accounts = int(input("Número de cuentas (1-10): ").strip())
            if num_accounts < 1 or num_accounts > 10:
                print("❌ Por favor ingresa un número entre 1 y 10")
                return
        except ValueError:
            print("❌ Por favor ingresa un número válido")
            return
        
        # Crear el bot
        bot = InstagramBot()
        
        # Iniciar proceso de creación
        print(f"\n🚀 Iniciando creación de {num_accounts} cuenta(s)...")
        successful = bot.create_multiple_accounts(num_accounts)
        
        print(f"\n✅ Proceso completado!")
        print(f"📊 Cuentas creadas exitosamente: {successful}/{num_accounts}")
        
        if successful == 0:
            print("❌ No se pudo crear ninguna cuenta. Verifica tu conexión y vuelve a intentar.")
        elif successful < num_accounts:
            print("⚠️ Algunas cuentas no se pudieron crear. Esto es normal debido a las medidas de Instagram.")
        else:
            print("🎉 ¡Todas las cuentas fueron creadas exitosamente!")
            
    except KeyboardInterrupt:
        print("\n\n⚠️ Proceso interrumpido por el usuario")
        print("🧹 Limpiando recursos...")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        print("🔧 Por favor reporta este error para obtener ayuda")
    
    print("\n👋 ¡Gracias por usar Instagram Bot!")

if __name__ == "__main__":
    main()