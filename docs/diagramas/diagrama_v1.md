# Diagrama v1 — Flujo básico del MVP

```mermaid
flowchart TD
    A([Inicio]) --> B[Mostrar menú básico]
    B --> C{Opción válida?}
    C -- No --> D[Mostrar opción inválida]
    D --> B
    C -- Salir --> Z([Fin])
    C -- Calcular distancia --> E[Solicitar ciudad y país de origen]
    E --> F[Solicitar ciudad y país de destino]
    F --> G[Validar entradas]
    G --> H[Consultar coordenadas]
    H --> I{Se encontraron ambas ciudades?}
    I -- No --> J[Mostrar ciudad no encontrada]
    J --> B
    I -- Sí --> K[Calcular distancia Haversine]
    K --> L[Convertir km a millas]
    L --> M[Calcular tiempos estimados]
    M --> N[Mostrar resumen]
    N --> B
```
