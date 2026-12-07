"""
recursos.py - Orientación para encontrar recursos comunitarios: el servicio 211.

LocalHelp NO guarda ni inventa una lista de organizaciones, direcciones o teléfonos
(se desactualizan y podrían dar información falsa). Para CUALQUIER recurso que la
persona necesite (vivienda, educación, comida, salud, empleo...) el programa le
explica cómo comunicarse con el 211: un servicio gratuito y confidencial que conecta
con ayuda local y cuyo número es el mismo en todo el país.

No necesita Internet ni pide datos personales. Importa solo ``utils``.
"""

import utils

TELEFONO = "211"
TEXTO_AL = "898211"
SITIO_WEB = "https://www.211.org"
EMERGENCIAS = "911"
CRISIS_EMOCIONAL = "988"

# Opción del menú -> (tipo de ayuda, ejemplos de lo que cubre)
AYUDAS = {
    "1": ("Comida", "bancos de alimentos, despensas y comedores"),
    "2": ("Vivienda y refugio", "ayuda con la renta, personas sin hogar y refugios"),
    "3": ("Salud", "clínicas comunitarias, salud mental y seguro médico"),
    "4": ("Educación", "escuelas, clases para adultos, inglés como segundo idioma y cuidado infantil"),
    "5": ("Servicios sociales", "ayuda económica, pago de servicios públicos y empleo"),
    "6": ("Organizaciones de asistencia", "organizaciones sin fines de lucro, voluntariado y donaciones"),
    "7": ("Otro tipo de ayuda", "cualquier otra necesidad"),
}


def resolver_ayuda(texto):
    """Devuelve (tipo, ejemplos) a partir del número del menú o del nombre escrito.

    Lanza ValueError si no corresponde a ninguna opción.
    """
    if texto.strip() in AYUDAS:          # número exacto (así "-1" o "1." no cuentan como "1")
        return AYUDAS[texto.strip()]
    t = utils.normalizar_texto(texto)
    for tipo, ejemplos in AYUDAS.values():
        if t and t == utils.normalizar_texto(tipo):
            return tipo, ejemplos
    raise ValueError(f"Opción no válida. Elige un número del 1 al {len(AYUDAS)}.")


def mensaje_211(tipo, ejemplos):
    """Texto que explica cómo pedir ayuda al 211 para el tipo de ayuda elegido."""
    return "\n".join([
        f"Para recibir ayuda con: {tipo.upper()}",
        f"({ejemplos})",
        "",
        f"        >>>  LLAMA AL {TELEFONO}  <<<",
        "",
        "El 211 es un servicio gratuito y confidencial. Una persona te escucha y te",
        "indica qué organizaciones de TU zona pueden ayudarte, sea cual sea la",
        "necesidad: vivienda, educación, comida, salud, empleo y más.",
        "",
        "Cómo comunicarte con el 211:",
        f"  - Llamando: marca {TELEFONO} desde un teléfono fijo o celular.",
        f"  - Por texto: en muchas zonas puedes enviar tu código postal al {TEXTO_AL}.",
        f"  - Por Internet: {SITIO_WEB} (búsqueda y, en muchas zonas, chat).",
        "",
        "Lo que conviene saber:",
        "  - Funciona en los 50 estados de EE. UU., el Distrito de Columbia y Puerto Rico,",
        "    y en partes de Canadá. En otros países este número no existe.",
        f"  - Si no funciona en tu zona, entra a {SITIO_WEB} para ver cómo obtener ayuda.",
        "  - Muchos centros atienden en varios idiomas, incluido español: pídelo al llamar.",
        "  - Es una línea de información y orientación, NO de emergencias.",
        f"    Emergencia: llama al {EMERGENCIAS}.  Crisis emocional: llama o escribe al {CRISIS_EMOCIONAL}.",
    ])
