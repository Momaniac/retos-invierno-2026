"""Dice qué actividades le tocan a una persona.

Uso: python3 mis-actividades.py "Nombre completo"

El nombre se escribe como en el formulario de verificación de estancia. No importan mayúsculas, acentos
ni el orden; con un nombre de cuatro palabras basta con tres. asignacion.json no guarda nombres, solo su huella.
"""
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

AQUI = Path(__file__).parent
PARTICULAS = {"de", "del", "la", "las", "los", "y", "e"}


def palabras(nombre):
    t = unicodedata.normalize("NFKD", nombre.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return [w for w in re.findall(r"[a-z]+", t) if w not in PARTICULAS]


def huella(palabras, datos):
    clave = " ".join(sorted(palabras))
    return hashlib.pbkdf2_hmac("sha256", clave.encode(), datos["sal"].encode(), datos["iteraciones"]).hex()[:24]


def main():
    if len(sys.argv) < 2:
        sys.exit('Uso: python3 mis-actividades.py "Nombre completo"')
    datos = json.loads((AQUI / "asignacion.json").read_text(encoding="utf-8"))
    suyas = datos["personas"].get(huella(palabras(" ".join(sys.argv[1:])), datos))
    if suyas is None:
        sys.exit("No encontré ese nombre. Escríbelo completo, como en el formulario de verificación de estancia.")
    if suyas == "varias":
        sys.exit("Ese nombre coincide con más de una persona. Escríbelo completo, con tus dos apellidos.")
    for aid in suyas:
        ficha = next(AQUI.glob(f"equipo-*/{aid}-*/ACTIVIDAD.md"))
        titulo = ficha.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
        print(f"{titulo}\n    {ficha.relative_to(AQUI)}")


if __name__ == "__main__":
    main()
