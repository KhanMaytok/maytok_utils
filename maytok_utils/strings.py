import random
import string
from typing import Optional, Union


def strip_or_empty(value: Optional[Union[str, bytes]]) -> str:
    """Devuelve la cadena `value` con .strip() si es str o bytes.
    - Si `value` es una `str`, devuelve `value.strip()`.
    - Si `value` es `bytes`, decodifica como UTF-8 (reemplazando bytes inválidos) y devuelve el resultado strippeado.
    - Para `None` o cualquier otro tipo, devuelve la cadena vacía.
    Esta función evita AttributeError que ocurriría si se llama .strip() sobre
    tipos no string (ej. int, list, objetos personalizados).
    """
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, bytes):
        return value.decode('utf-8', errors='replace').strip()
    return ''


def to_base36(num: int) -> str:
    chars = string.digits + string.ascii_lowercase
    result = ""
    while num:
        num, i = divmod(num, 36)
        result = chars[i] + result
    return result or "0"


def random_string(length: int) -> str:
    chars = string.ascii_lowercase + string.digits
    return ''.join(random.choices(chars, k=length))
