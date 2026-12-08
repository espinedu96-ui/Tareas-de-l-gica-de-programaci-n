"""
Gestor de contraseñas - código base (versión de consola)

Sigue el diagrama de flujo del programa:
    Inicio -> ¿existe cuenta? -> registrar (si no) -> iniciar sesión (máx. 3 intentos)
    -> menú principal (se repite hasta elegir "Salir") -> Fin

Requisitos:
    pip install cryptography

Notas de seguridad de esta versión base:
    - La contraseña maestra NUNCA se guarda. Solo se usa para derivar la clave
      de cifrado (PBKDF2 + sal aleatoria).
    - La bóveda se guarda cifrada con Fernet (AES-128-CBC + HMAC, de la
      librería "cryptography").
    - Quedan fuera de esta base: biometría, sincronización, verificación real
      de filtraciones con una API externa y la interfaz web/móvil.
"""

import base64
import getpass
import hashlib
import json
import os
import secrets
import string

from cryptography.fernet import Fernet, InvalidToken

# --------------------------------------------------------------------------
# Constantes
# --------------------------------------------------------------------------
ARCHIVO_BOVEDA = "boveda.dat"
MAX_INTENTOS = 3
LONGITUD_MINIMA = 8
ITERACIONES = 390_000
TAMANO_SAL = 16

# Contraseñas muy comunes (simulación sencilla de una lista de filtraciones)
CONTRASENAS_COMUNES = ["123456", "password", "qwerty", "12345678", "abc123", "admin"]


# --------------------------------------------------------------------------
# Capa de seguridad: clave maestra y cifrado
# --------------------------------------------------------------------------
def derivar_clave(contrasena_maestra, sal):
    """Deriva una clave de cifrado a partir de la contraseña maestra y una sal."""
    clave = hashlib.pbkdf2_hmac(
        "sha256", contrasena_maestra.encode("utf-8"), sal, ITERACIONES
    )
    return base64.urlsafe_b64encode(clave)


def guardar_boveda(boveda, clave, sal):
    """Cifra la bóveda y la escribe en disco (sal + datos cifrados)."""
    token = Fernet(clave).encrypt(json.dumps(boveda).encode("utf-8"))
    with open(ARCHIVO_BOVEDA, "wb") as archivo:
        archivo.write(sal + token)


def abrir_boveda(contrasena_maestra):
    """
    Intenta descifrar la bóveda con la contraseña maestra.
    Devuelve (boveda, clave, sal) si es correcta o (None, None, None) si no.
    """
    with open(ARCHIVO_BOVEDA, "rb") as archivo:
        contenido = archivo.read()

    sal, token = contenido[:TAMANO_SAL], contenido[TAMANO_SAL:]
    clave = derivar_clave(contrasena_maestra, sal)

    try:
        boveda = json.loads(Fernet(clave).decrypt(token).decode("utf-8"))
    except InvalidToken:
        return None, None, None

    return boveda, clave, sal


# --------------------------------------------------------------------------
# Capa de lógica de negocio: generador y analizador
# --------------------------------------------------------------------------
def evaluar_fortaleza(contrasena):
    """Clasifica la contraseña como 'débil', 'media' o 'fuerte'."""
    puntos = 0

    # Puntos por longitud
    if len(contrasena) >= 12:
        puntos += 2
    elif len(contrasena) >= LONGITUD_MINIMA:
        puntos += 1

    # Un punto por cada tipo de carácter presente (for + if)
    categorias = [
        string.ascii_lowercase,
        string.ascii_uppercase,
        string.digits,
        string.punctuation,
    ]
    for categoria in categorias:
        if any(caracter in categoria for caracter in contrasena):
            puntos += 1

    # Una contraseña común siempre es débil
    if contrasena.lower() in CONTRASENAS_COMUNES:
        return "débil"

    if puntos >= 5:
        return "fuerte"
    elif puntos >= 3:
        return "media"
    else:
        return "débil"