# Pseudocódigo v1 — MVP de cálculo de distancias

**Alcance:** versión base del proyecto centrada en consultar dos ciudades y calcular la distancia, antes de incorporar las extensiones.

```text
INICIO
  MOSTRAR bienvenida
  REPETIR
    MOSTRAR menú básico
    LEER opción

    SI opción = salir
      MOSTRAR despedida
      TERMINAR
    FIN SI

    SI opción no corresponde al cálculo de distancia
      MOSTRAR opción inválida
      VOLVER al menú
    FIN SI

    PEDIR ciudad de origen
    VALIDAR que el campo no esté vacío
    PEDIR país de origen
    VALIDAR que el campo no esté vacío

    PEDIR ciudad de destino
    VALIDAR que el campo no esté vacío
    PEDIR país de destino
    VALIDAR que el campo no esté vacío

    CONSULTAR Open-Meteo para obtener coordenadas
    SI la ciudad no existe
      MOSTRAR mensaje de ciudad no encontrada
      VOLVER al menú
    FIN SI

    CREAR los datos de origen y destino
    CALCULAR distancia en kilómetros con Haversine
    CONVERTIR kilómetros a millas
    CALCULAR tiempo estimado de avión y automóvil
    MOSTRAR distancia y tiempos
  FIN REPETIR
FIN
```

## Datos y fórmulas principales

- Entradas: ciudad y país de origen, ciudad y país de destino.
- Coordenadas: latitud y longitud obtenidas del servicio de geocodificación.
- Distancia: fórmula Haversine, expresada en kilómetros.
- Conversión: kilómetros multiplicados por `0.621371` para obtener millas.
- Tiempo estimado: distancia dividida por una velocidad media configurada.

> Esta versión representa el alcance funcional del MVP. La versión final amplía el menú y utiliza la clase `Ciudad`, validaciones más completas, manejo de errores, caché y dos extensiones.
