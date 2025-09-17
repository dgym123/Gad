# 🔒 Sistema de User Agents y Anti-Detección Avanzado

## 🚀 Características Principales

### 📱 400+ User Agents Reales
- **Chrome**: Windows, Mac, Linux (múltiples versiones)
- **Firefox**: Todas las plataformas y versiones recientes
- **Safari**: Mac y iOS (diferentes versiones)
- **Edge**: Windows y Mac
- **Opera**: Múltiples plataformas
- **Navegadores móviles**: Android, iOS
- **Navegadores especializados**: Brave, Vivaldi, Yandex, UC Browser

### 🛡️ Técnicas Anti-Detección Avanzadas

#### 🎭 Rotación de Identidad
- User agents aleatorios de 400+ opciones reales
- Viewports variables según dispositivo
- Headers HTTP realistas
- Configuraciones de idioma dinámicas
- Zonas horarias variables

#### ⏱️ Comportamiento Humano
- Delays aleatorios entre acciones
- Patrones de escritura humanos
- Movimientos de mouse simulados
- Tiempos de carga de página realistas
- Intervalos de scroll naturales

#### 🔧 Configuración de Navegador
- 25+ argumentos anti-detección
- Scripts JavaScript para ocultar automatización
- Configuración de contexto stealth
- Headers adicionales realistas
- Simulación de plugins

#### 📊 Gestión de Sesiones
- Límites de cuentas por sesión
- Tiempos de descanso automáticos
- Logging de intentos
- Estadísticas de éxito
- Detección de patrones sospechosos

## 🎯 Uso del Sistema

### Inicialización
```python
from user_agents_stealth import AccountCreationStealth

# Crear instancia del sistema
stealth = AccountCreationStealth()

# Preparar sesión
config = stealth.prepare_stealth_session()
```

### Funciones Principales

#### 🎲 User Agents Aleatorios
```python
stealth_agents = StealthUserAgents()
user_agent = stealth_agents.get_random_user_agent()
```

#### 🖥️ Viewports Dinámicos
```python
viewport = stealth_agents.get_random_viewport()
# Ejemplo: {'width': 1920, 'height': 1080}
```

#### 🌐 Headers Realistas
```python
headers = stealth_agents.get_realistic_headers()
```

#### ⏳ Delays Humanos
```python
StealthTechniques.human_delay(1.0, 3.0)
StealthTechniques.typing_pattern_delay()
```

### Integración con Instagram Bot

El sistema está completamente integrado con `instagram_bot.py`:

1. **Carga automática** de 400+ user agents
2. **Configuración dinámica** en cada sesión
3. **Logging automático** de intentos
4. **Headers realistas** en cada request
5. **Scripts anti-detección** inyectados

## 📈 Estadísticas y Monitoreo

### Información de Sesión
- User agent actual
- Viewport configurado
- Idioma y zona horaria
- Plataforma detectada

### Métricas de Rendimiento
- Total de intentos
- Cuentas exitosas
- Tasa de éxito
- Intentos recientes
- Recomendaciones de descanso

## 🔐 Características de Seguridad

### Evasión de Detección
- ✅ Oculta indicadores de WebDriver
- ✅ Simula plugins del navegador
- ✅ Varía fingerprints de canvas
- ✅ Configura headers realistas
- ✅ Usa argumentos de navegador stealth

### Gestión Inteligente
- ✅ Límites automáticos de uso
- ✅ Detección de patrones sospechosos
- ✅ Rotación de configuraciones
- ✅ Logging detallado
- ✅ Métricas de rendimiento

## 🎨 Personalización

### Agregar User Agents
```python
# En user_agents_stealth.py, línea ~14
self.user_agents.append("Tu nuevo User Agent aquí")
```

### Configurar Límites
```python
# Modificar en StealthTechniques.session_management()
'max_accounts_per_session': 5,  # Máximo por sesión
'daily_account_limit': 20,      # Límite diario
```

### Ajustar Delays
```python
# Personalizar tiempos en StealthTechniques
'session_duration': (300, 3600),    # 5min a 1hora
'page_view_duration': (10, 180),    # 10seg a 3min
```

## 🚀 Ejecutar el Bot

```bash
python main.py
```

El sistema mostrará:
- 🔒 User agents cargados
- 🛡️ Técnicas activadas
- 🎭 Configuración actual
- 📊 Estadísticas en tiempo real

## ⚠️ Consideraciones

1. **Uso Ético**: Este sistema debe usarse responsablemente
2. **Términos de Servicio**: Respeta las políticas de las plataformas
3. **Límites**: No excedas los límites recomendados
4. **Monitoreo**: Revisa las estadísticas regularmente

## 🛠️ Mantenimiento

- **Actualizar User Agents**: Agrega nuevos navegadores regularmente
- **Ajustar Delays**: Optimiza según resultados
- **Revisar Logs**: Analiza patrones de éxito/fracaso
- **Actualizar Scripts**: Mantén técnicas anti-detección actualizadas

---

💡 **Tip**: El sistema se autoajusta basado en el rendimiento, pero puedes personalizar todos los parámetros según tus necesidades específicas.