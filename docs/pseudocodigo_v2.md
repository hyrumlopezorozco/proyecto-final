# Pseudocódigo v2 — LocalHelp completo

**Alcance:** versión final documentada del proyecto, con clase `Ciudad`, manejo de errores, caché, dos extensiones y módulos locales de asistencia comunitaria.

```text
INICIO
  MOSTRAR bienvenida
  REPETIR
    MOSTRAR menú con opciones 1 a 8
    LEER opción y quitar espacios externos

    SI entrada termina o el usuario elige 8
      MOSTRAR despedida
      TERMINAR
    FIN SI

    SI opción no es válida
      MOSTRAR mensaje de opción inválida
      VOLVER al menú
    FIN SI

    EJECUTAR la operación seleccionada
      SI opción = 1: calcular distancia
        PEDIR ciudad y país de origen
        PEDIR ciudad y país de destino
        VALIDAR entradas vacías y espacios
        CONSULTAR caché de coordenadas
        SI no está en caché, consultar Open-Meteo
        SI no se encuentra una ciudad
          MOSTRAR "Ciudad no encontrada"
          REGRESAR al menú
        FIN SI
        CREAR objetos Ciudad
        SI origen y destino son iguales
          INFORMAR y volver a pedir un destino diferente
        FIN SI
        CALCULAR distancia Haversine, millas y tiempos estimados
        INTENTAR consultar ruta adicional con OSRM
        SI OSRM falla, mostrar que la ruta no está disponible
        MOSTRAR resumen

      SI opción = 2: consultar clima
        PEDIR ciudad y país
        OBTENER coordenadas con api.py y caché
        CONSULTAR Open-Meteo Forecast
        MOSTRAR clima actual y pronóstico

      SI opción = 3: convertir monedas
        MOSTRAR submenú de conversión o lista de monedas
        VALIDAR códigos y cantidad
        CONSULTAR tasas del proveedor
        CALCULAR y mostrar resultado y fecha de actualización

      SI opción = 4: orientar sobre recursos comunitarios
        PEDIR categoría de ayuda
        MOSTRAR información para comunicarse con 211

      SI opción = 5: registrar solicitud
        PEDIR alias, ciudad, país, categoría y descripción
        VALIDAR datos y evitar correo/teléfono
        MOSTRAR resumen y pedir confirmación
        GUARDAR solicitud en JSON local con identificador único

      SI opción = 6: consultar solicitudes
        PERMITIR listar, filtrar pendientes, buscar por ID o cambiar estado

      SI opción = 7: mostrar estadísticas
        LEER solicitudes locales
        CALCULAR totales, categorías y estados
        MOSTRAR estado del caché y permitir vaciarlo
    FIN EJECUTAR

    CAPTURAR cancelación, errores de aplicación, errores de red y Ctrl+C
    MOSTRAR un mensaje claro sin traza técnica
    REGRESAR al menú
  FIN REPETIR
FIN
```

## Cambios respecto a v1

1. La información de cada ciudad se encapsula en la clase `Ciudad`.
2. Se distingue una ciudad no encontrada (`None`) de un error de red (excepción de conexión).
3. Las coordenadas consultadas se guardan en un caché en memoria.
4. Se añadieron clima y conversión de monedas como extensiones independientes.
5. Se añadieron módulos locales para orientación al 211, registro de solicitudes y estadísticas.
6. Se amplió la validación de entradas, la gestión de errores y la documentación.
