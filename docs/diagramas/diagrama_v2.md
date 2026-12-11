# Diagrama v2 — Flujo del programa final

```mermaid
flowchart TD
    A([Inicio]) --> B[Mostrar menú]
    B --> C{Opción 1 a 8}
    C -- Inválida --> D[Mensaje de opción inválida]
    D --> B
    C -- 8 Salir --> Z([Fin])
    C -- 1 Distancia --> E[Validar origen y destino]
    E --> F[API de coordenadas y caché]
    F --> G{Ciudades encontradas?}
    G -- No --> H[Ciudad no encontrada; volver al menú]
    H --> B
    G -- Sí --> I[Crear objetos Ciudad]
    I --> J[Haversine, millas y tiempos]
    J --> K[Consulta adicional OSRM]
    K --> L[Mostrar resumen]
    L --> B
    C -- 2 Clima --> M[Ciudad y país]
    M --> N[Open-Meteo Forecast]
    N --> O[Mostrar clima y pronóstico]
    O --> B
    C -- 3 Monedas --> P[Validar moneda y cantidad]
    P --> Q[ExchangeRate-API]
    Q --> R[Mostrar conversión]
    R --> B
    C -- 4 Recursos --> S[Orientación al 211]
    S --> B
    C -- 5 Registrar --> T[Validar y guardar solicitud JSON]
    T --> B
    C -- 6 Consultar --> U[Listar, buscar o cambiar estado]
    U --> B
    C -- 7 Estadísticas --> V[Calcular estadísticas y ver caché]
    V --> B
```
