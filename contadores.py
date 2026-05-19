# CONTADOR DE LETRAS
def contar_letras(dato: str) -> int:
    """
    Recorre de forma manual la cadena de caracteres ingresada y cuenta
    la cantidad total de letras del abecedario (tanto minúsculas como mayúsculas).

    Args:
        dato (str): La cadena de caracteres que representa la contraseña a analizar.

    Returns:
        int: La cantidad total de caracteres alfabéticos encontrados en la contraseña.
    """
    
    letras = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ" 
    contador_letras = 0
    for i in range(len(dato)):
        for n in range(len(letras)):
            if dato[i] == letras[n]:
                contador_letras = contador_letras + 1
    return contador_letras


# CONTADOR DE NUMEROS
def contar_numeros(dato: str) -> int:
    """
    Recorre de forma manual la cadena de caracteres ingresada y cuenta 
    la cantidad total de dígitos numéricos (del 0 al 9) presentes.

    Args:
        dato (str): La cadena de caracteres que representa la contraseña a analizar.

    Returns:
        int: La cantidad total de caracteres numéricos encontrados en la contraseña.
    """
    
    numeros = "0123456789"
    contador_numeros = 0
    for i in range(len(dato)):
        for n in range(len(numeros)):
            if dato[i] == numeros[n]:
                contador_numeros = contador_numeros + 1
    return contador_numeros


# CONTADOR DE SIMBOLOS
def contar_simbolos(dato: str) -> int:
    """
    Recorre de forma manual la cadena de caracteres ingresada y cuenta 
    la cantidad total de símbolos permitidos especificados por la cátedra.

    Args:
        dato (str): La cadena de caracteres que representa la contraseña a analizar.

    Returns:
        int: La cantidad total de caracteres especiales o símbolos encontrados.
    """

    simbolos = "!“#$%&‘()*+,-./"
    contador_simbolos = 0
    for i in range(len(dato)):
        for n in range(len(simbolos)):
            if dato[i] == simbolos[n]:
                contador_simbolos = contador_simbolos + 1
    return contador_simbolos


# CONTADOR DE ESPACIOS
def contar_espacios(dato: str) -> int:
    """
    Recorre de forma manual la cadena de caracteres ingresada y cuenta 
    la cantidad total de espacios en blanco presentes.

    Args:
        dato (str): La cadena de caracteres que representa la contraseña a analizar.

    Returns:
        int: La cantidad total de espacios en blanco encontrados en la contraseña.
    """
    espacios = " "
    contador_espacios = 0
    for i in range(len(dato)):
        for n in range(len(espacios)):
            if dato[i] == espacios[n]:
                contador_espacios = contador_espacios + 1
    return contador_espacios


