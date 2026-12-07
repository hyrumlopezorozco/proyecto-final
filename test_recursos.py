"""Pruebas de recursos.py: orientación al 211 (sin base de datos de recursos y sin Internet)."""
import pytest

import recursos


def test_hay_opciones_para_vivienda_y_educacion_y_otros():
    tipos = [tipo for tipo, _ in recursos.AYUDAS.values()]
    assert "Vivienda y refugio" in tipos and "Educación" in tipos
    assert "Comida" in tipos and "Salud" in tipos and "Otro tipo de ayuda" in tipos
    assert list(recursos.AYUDAS) == ["1", "2", "3", "4", "5", "6", "7"]


@pytest.mark.parametrize("opcion", sorted(recursos.AYUDAS))
def test_todas_las_opciones_indican_llamar_al_211(opcion):
    texto = recursos.mensaje_211(*recursos.AYUDAS[opcion])
    assert "LLAMA AL 211" in texto
    assert recursos.AYUDAS[opcion][0].upper() in texto
    assert "https://www.211.org" in texto and "898211" in texto


def test_el_mensaje_explica_que_no_es_para_emergencias():
    texto = recursos.mensaje_211(*recursos.AYUDAS["7"])
    assert "NO de emergencias" in texto and "911" in texto and "988" in texto


def test_el_mensaje_dice_donde_funciona_y_donde_no():
    texto = recursos.mensaje_211(*recursos.AYUDAS["2"])
    assert "50 estados" in texto and "Puerto Rico" in texto
    assert "En otros países este número no existe" in texto
    assert "español" in texto


def test_el_mensaje_no_inventa_organizaciones_ni_telefonos():
    """Solo aparecen los números oficiales (211, 898211, 911, 988): ninguna lista de lugares."""
    import re
    textos = " ".join(recursos.mensaje_211(*v) for v in recursos.AYUDAS.values())
    numeros = set(re.findall(r"\d[\d-]*\d|\d", textos))
    assert numeros <= {"211", "898211", "911", "988", "50"}


@pytest.mark.parametrize("texto, esperado", [
    ("1", "Comida"), ("2", "Vivienda y refugio"), ("4", "Educación"), ("7", "Otro tipo de ayuda"),
    ("vivienda y refugio", "Vivienda y refugio"), ("EDUCACION", "Educación"),
    (" 2 ", "Vivienda y refugio"),
])
def test_resolver_ayuda_valida(texto, esperado):
    assert recursos.resolver_ayuda(texto)[0] == esperado


@pytest.mark.parametrize("texto", ["", "   ", "0", "8", "abc", "-1", "+1", "1.", "1.5", "(2)"])
def test_resolver_ayuda_invalida(texto):
    with pytest.raises(ValueError):
        recursos.resolver_ayuda(texto)


def test_el_modulo_no_usa_internet():
    """recursos.py solo importa utils: no hay requests ni api, así que funciona sin conexión."""
    import ast
    import inspect
    arbol = ast.parse(inspect.getsource(recursos))
    importados = {n.names[0].name for n in ast.walk(arbol) if isinstance(n, ast.Import)}
    importados |= {n.module for n in ast.walk(arbol) if isinstance(n, ast.ImportFrom)}
    assert importados == {"utils"}
