# LocalHelp — Sistema de asistencia comunitaria

**Integrantes:** Hyrum y Delside  
**Curso:** CS 1400 — Proyecto final  
**Lenguaje:** Python 3.9 o superior (desarrollado y probado por el equipo con Python 3.12)

LocalHelp es un programa de consola que calcula la distancia entre dos ciudades, estima tiempos de viaje y ofrece dos extensiones: consulta del clima y conversión de monedas. También contiene una propuesta de asistencia comunitaria que orienta al usuario hacia el servicio 211 y permite registrar y consultar solicitudes localmente.

## Funciones del programa

| Menú | Función | Descripción |
|---|---|---|
| 1 | Distancia entre ciudades | Busca las coordenadas de origen y destino, calcula la distancia en línea recta con Haversine y muestra kilómetros, millas y tiempos estimados. |
| 2 | Clima | Muestra temperatura, condiciones, humedad, viento y pronóstico de cuatro días para una ciudad. |
| 3 | Conversor de monedas | Convierte una cantidad entre códigos de moneda admitidos por ExchangeRate-API y muestra la tasa y su fecha de actualización. |
| 4 | Recursos comunitarios | Explica cómo solicitar orientación gratuita mediante el 211. |
| 5 | Registrar solicitud | Guarda una solicitud local con alias, ciudad, país, categoría y descripción. |
| 6 | Consultar solicitudes | Permite ver solicitudes, filtrar pendientes, buscar por identificador y cambiar estados. |
| 7 | Estadísticas | Resume solicitudes almacenadas y muestra el estado del caché de ciudades. |
| 8 | Salir | Cierra el programa limpiamente. |

Las opciones 1, 2 y 3 usan servicios de Internet. Las opciones 4, 5, 6 y 7 funcionan localmente y no necesitan conexión.

## Requisitos

- Python 3.9 o superior. El proyecto se desarrolló y se probó con Python 3.12.
- `requests` para las consultas HTTP.
- `pytest` para ejecutar las pruebas automatizadas (solo desarrollo).
- Conexión a Internet para geolocalización, clima, tasas de cambio y rutas terrestres adicionales.

## Instalación

Clona el repositorio y entra en su carpeta:

```bash
git clone https://github.com/hyrumlopezorozco/proyecto-final.git
cd proyecto-final
```

Crea y activa un entorno virtual (recomendado):

```bash
python -m venv .venv
```

En macOS o Linux:

```bash
source .venv/bin/activate
```

En Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Instala las dependencias:

```bash
python -m pip install -r requirements.txt
```

## Cómo ejecutar

Desde la carpeta raíz del proyecto:

```bash
python main.py
```

El programa abre un menú principal. Sigue las instrucciones en pantalla. En las preguntas de una operación puedes escribir `cancelar` para regresar al menú. Para cerrar el programa, elige la opción `8`.

## Ejemplo de uso del MVP

Ejemplo de consulta: **Salt Lake City, Estados Unidos → Ciudad de Guatemala, Guatemala**, en kilómetros.

```text
--- ORIGEN ---
Ciudad de origen: Salt Lake City
País de origen: Estados Unidos

--- DESTINO ---
Ciudad de destino: Ciudad de Guatemala
País de destino: Guatemala

Unidad de distancia (km / millas): km

RESULTADO DEL CÁLCULO
ORIGEN:
Ciudad: Salt Lake City
País: Estados Unidos

DESTINO:
Ciudad: Ciudad de Guatemala
País: Guatemala

DISTANCIA (en línea recta):
Kilómetros: aproximadamente 3,565 km
Millas: aproximadamente 2,215 mi

TIEMPO ESTIMADO:
Avión: aproximadamente 4 h 27 min
Automóvil: aproximadamente 44 h 34 min
```

Los valores son aproximados; los valores exactos se calculan con las coordenadas que devuelve Open-Meteo. La línea de tiempo por carretera, cuando está disponible, es una consulta adicional a OSRM.

## Extensiones

### Extensión 1 — Consulta del clima (`clima.py`, opción 2)

Pide el nombre de una ciudad y su país. El programa obtiene sus coordenadas mediante `api.py` y consulta Open-Meteo Forecast. Muestra temperatura, condiciones, humedad, viento y pronóstico.

Ejemplo del formato de salida (los valores cambian según la ciudad y el momento de la consulta):

```text
Ciudad:        Salt Lake City, Estados Unidos
Temperatura:   [valor actual] °C
Condiciones:   [condición actual]
Humedad:       [valor] %
Viento:        [valor] km/h
PRONÓSTICO:
  [fecha]: [mínima]/[máxima] °C  [condición]
```

### Extensión 2 — Conversor de monedas (`divisas.py`, opción 3)

Permite introducir moneda de origen, moneda de destino y cantidad. También permite consultar la lista de códigos admitidos. Acepta cantidades decimales y valida códigos y cantidades antes de consultar el servicio.

Ejemplo ilustrativo del formato (la tasa real se obtiene al ejecutar el programa):

```text
Cantidad:       10.00 USD
Equivale a:     [resultado] EUR
Tasa:           1 USD = [tasa actual] EUR
Actualizado:    [fecha informada por el proveedor]
```

## Clase `Ciudad` (Paso 7)

La clase `Ciudad`, definida en `ciudad.py`, agrupa el nombre, país, latitud y longitud. Valida sus datos, permite convertirlos a diccionario y calcula la distancia a otra instancia mediante `distancia_a()`. El menú utiliza objetos `Ciudad` para el origen y el destino.

## Validación y manejo de errores

El programa valida campos vacíos, entradas con espacios, unidades incorrectas, códigos de moneda y cantidades. Las ciudades inexistentes muestran **“Ciudad no encontrada”** y devuelven al menú principal. Los errores de conexión, tiempo de espera y respuestas inesperadas se convierten en mensajes comprensibles; la aplicación no debe mostrar trazas técnicas al usuario.

Si el origen y el destino son el mismo lugar, el programa informa el problema y vuelve a pedir un destino diferente. Una opción de menú no numérica o fuera del rango permitido muestra un mensaje de opción inválida.

## APIs utilizadas

- [Open-Meteo Geocoding API](https://open-meteo.com/en/docs/geocoding-api): búsqueda de coordenadas de ciudades.
- [Open-Meteo Forecast API](https://open-meteo.com/en/docs): clima actual y pronóstico.
- [ExchangeRate-API, endpoint abierto](https://www.exchangerate-api.com/docs/free): tasas de cambio.
- [OSRM](https://project-osrm.org/): consulta adicional de distancia y duración por carretera mediante su servidor público de demostración.

Los servicios configurados no requieren una clave API. No agregues credenciales privadas al repositorio. Los parámetros opcionales se configuran mediante variables de entorno o un archivo `.env` local basado en `.env.example`.

## Limitaciones conocidas

- La distancia principal se calcula en línea recta con Haversine; no representa la distancia por carretera.
- Los tiempos de avión y automóvil son estimaciones con velocidades medias fijas, no itinerarios ni horarios reales.
- OSRM es un servicio adicional y su servidor público puede no responder o no encontrar una ruta terrestre.
- El caché de coordenadas vive solamente durante la sesión; se borra al cerrar el programa.
- El clima y las tasas dependen de la disponibilidad y actualización de servicios externos.
- La opción 4 orienta al usuario hacia 211; no consulta una base de organizaciones ni sustituye servicios de emergencia. Ante una emergencia se debe llamar al 911.
- Las solicitudes se guardan en el equipo local y no se envían a organizaciones.
- La disponibilidad del 211 depende de la zona geográfica; consulta [211.org](https://www.211.org) para información oficial.

## Estructura del proyecto

```text
proyecto-final/
├── main.py                 # menú y flujo de usuario
├── ciudad.py               # clase Ciudad
├── api.py                  # geocodificación, HTTP y rutas
├── utils.py                # Haversine, conversiones, tiempos y validaciones
├── cache.py                # caché de coordenadas en memoria
├── clima.py                # extensión de clima
├── divisas.py              # extensión de monedas
├── recursos.py             # orientación al 211
├── solicitudes.py          # registro local de solicitudes
├── estadisticas.py         # estadísticas locales
├── config.py               # configuración y variables de entorno
├── errores.py              # excepciones de la aplicación
├── test_*.py               # pruebas automatizadas
├── conftest.py             # fixtures y red simulada para pruebas
├── requirements.txt        # dependencia de ejecución
├── requirements-dev.txt    # dependencias de pruebas
├── .gitignore              # archivos que no deben subirse
├── .env.example             # ejemplo de configuración sin secretos
├── .vscode/launch.json     # configuración opcional de VS Code
└── docs/
    ├── README.md
    ├── pseudocodigo_v1.md
    ├── pseudocodigo_v2.md
    ├── feedback.md
    ├── arquitectura.md
    ├── notas_tecnicas.md
    ├── diagramas/
    └── capturas/
```

## Pruebas automatizadas

Instala las dependencias de desarrollo y ejecuta las pruebas:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

Las pruebas utilizan respuestas simuladas para que no dependan de Internet ni consulten servicios reales.

## Contribuciones

El equipo del proyecto está formado por **Hyrum** y **Delside**. La atribución de tareas debe describir el trabajo que cada integrante realizó realmente. El historial publicado actualmente identifica los commits disponibles en GitHub; cada integrante debe conservar y subir sus propias contribuciones significativas, con mensajes claros. No se deben inventar commits ni atribuir trabajo que otra persona realizó.

## Privacidad y seguridad

Se solicitan nombres de ciudad y país, no direcciones exactas. Para registrar una solicitud se utiliza un alias. No incluyas nombres reales, teléfonos, correos, claves API, archivos `.env` ni datos personales en el repositorio. El archivo local `data/solicitudes.json` está excluido mediante `.gitignore`.
