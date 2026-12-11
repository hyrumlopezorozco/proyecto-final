# Feedback del proyecto — Paso 9

Este archivo resume las observaciones y cambios que el equipo registró en `notas_tecnicas.md`. Es un resumen de trabajo, no una transcripción literal de la profesora; no se agregan citas textuales que no estén disponibles en el repositorio.

## Observaciones registradas y mejoras aplicadas

| Observación o necesidad registrada | Mejora aplicada | Evidencia en el código |
|---|---|---|
| El proyecto debía priorizar y demostrar primero el MVP de cálculo de distancias. | Se separó el núcleo de distancia de las funciones adicionales y se mantuvo como opción 1. | `main.py`, `utils.py`, `api.py` |
| Se debía aplicar correctamente la programación orientada a objetos. | Se creó la clase `Ciudad` para validar y agrupar datos de ciudad y calcular distancias entre objetos. | `ciudad.py`; uso desde `main.py` |
| Era necesario diferenciar ciudad inexistente de fallos de conexión. | La búsqueda devuelve `None` cuando no hay coincidencia y convierte errores HTTP/red en excepciones controladas. | `api.py`, `errores.py` |
| Las búsquedas repetidas podían consultar la API innecesariamente. | Se incorporó un caché en memoria para coordenadas. | `cache.py`, `api.py` |
| Las extensiones debían funcionar desde el menú sin reemplazar el MVP. | Se integraron consulta del clima y conversor de monedas como opciones separadas. | `clima.py`, `divisas.py`, `main.py` |
| La propuesta de recursos comunitarios no debía inventar ni mantener listados de organizaciones. | La opción de recursos orienta a llamar al 211 y evita mostrar organizaciones o contactos no verificados. | `recursos.py`, `main.py` |
| Se necesitaban controles para evitar que fallos externos cerraran el programa. | Se añadieron excepciones propias, tiempos de espera, mensajes para el usuario y pruebas con servicios simulados. | `api.py`, `errores.py`, `test_*.py`, `conftest.py` |

## Resultado

Las mejoras anteriores están reflejadas en los módulos y en las pruebas automatizadas. Para esta entrega final también se documenta el comportamiento esperado: cuando una ciudad no existe, el programa avisa y regresa al menú principal; los campos vacíos se vuelven a solicitar; las opciones no válidas no cierran el programa; y los errores de red se muestran sin trazas técnicas.

## Validación final pendiente del equipo

Antes de entregar, el equipo debe ejecutar las pruebas desde una clonación limpia, verificar las opciones 1, 2 y 3 con Internet real, probar las opciones locales, añadir capturas reales en `capturas/` y revisar que las contribuciones de ambos integrantes queden reflejadas mediante commits significativos.
