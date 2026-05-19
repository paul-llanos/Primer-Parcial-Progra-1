def validacion_contraseña(dato: str) -> bool:
    """
    Analiza y valida si una contraseña cumple con los requisitos mínimos de seguridad.

    Verifica que la cadena no esté vacía, tenga una longitud mínima de 8
    caracteres, no comience con un espacio en blanco y contenga al menos
    una letra del abecedario.

    Args:
        dato (str): La cadena de caracteres que representa la contraseña a validar.

    Returns:
        bool: True si la contraseña cumple con todas las validaciones obligatorias,
              False en caso contrario.
    """
    letras = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    hay_letra = False
    if dato == "":
        return False
    if len(dato) < 8:
        return False
    if dato[0] == " ":
        return False

    for i in range(len(dato)):
        for n in range(len(letras)):
            if dato[i] == letras[n]:
                hay_letra = True
                break

    if hay_letra:
        return True
    else:
        return False


def contraseña_vacia(contrasena: str) -> bool:
    """
    Verifica si la contraseña ingresada está vacía.

    Args:
        contrasena (str): La cadena de caracteres que se va a evaluar.

    Returns:
        bool: True si la contraseña es una cadena vacía (""), 
              False en caso contrario.
    """
    if contrasena == "":
        return True




