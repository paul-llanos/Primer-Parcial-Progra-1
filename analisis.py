from contadores import contar_numeros, contar_letras, contar_simbolos

def nivel_seguridad_contraseña(dato: str) -> int:
    """
    Evalúa y determina el nivel de seguridad de la contraseña ingresada.

    Analiza la composición de la cadena para clasificarla en tres niveles:
    - 1 (Baja): Si tiene entre 8 y 9 caracteres y está compuesta solo por letras.
    - 3 (Alta): Si tiene 12 o más caracteres y contiene letras, números y símbolos.
    - 2 (Media): Cualquier otra combinación que no cumpla los extremos anteriores.

    Args:
        dato (str): La cadena de caracteres que representa la contraseña a evaluar.

    Returns:
        int: Un número entero (1, 2 o 3) que representa el nivel de seguridad 
             (Baja, Media o Alta respectivamente).
    """

    numeros = "0123456789"
    caracteres = "!“#$%&‘()*+,-./"
    solo_letras = True
    no_tiene_caracteres = True

    for i in range(len(dato)):
        for n in range(len(numeros)):
            if dato[i] == numeros[n]:
                solo_letras = False
                break

    for i in range(len(dato)):
        for n in range(len(caracteres)):
            if dato[i] == caracteres[n]:
                no_tiene_caracteres = False
                break
    # nivel de seguridad 1 (baja)
    if (solo_letras == True and no_tiene_caracteres == True) and (
        len(dato) == 8 or len(dato) == 9
    ):
        return 1
    # nivel de seguridad 3 (alta)
    elif (no_tiene_caracteres == False and solo_letras == False) and len(dato) >= 12:
        return 3
    # nivel de seguridad 2 (media)
    else:
        return 2


def encontrar_caracter_canti_posi(dato: str, caracter: str) -> int:
    """
    Busca un carácter específico dentro de la contraseña, mostrando sus 
    posiciones e informando la cantidad total de apariciones.

    Recorre de forma manual la cadena de texto, compara cada elemento con el 
    carácter buscado e imprime en pantalla el índice (posición) cada vez que 
    encuentra una coincidencia.

    Args:
        dato (str): La cadena de caracteres que representa la contraseña a analizar.
        caracter (str): El carácter individual que se desea buscar dentro de la cadena.

    Returns:
        int: La cantidad total de veces (contador) que el carácter aparece en la contraseña.
    """

    contador = 0

    for i in range(len(dato)):
        if dato[i] == caracter:
            contador = contador + 1
            print(f"El caracter {caracter} aparece en la posicion:", i)
    return contador


def mostrar_contraseña_invertida(dato: str) -> None:
    """
        Da vuelta la contraseña de forma manual y la muestra en la consola 
        en una sola línea.

        Usa un bucle que empieza en la última letra de la contraseña y camina 
        hacia atrás casillero por casillero (restando uno en cada vuelta) 
        hasta llegar a la primera letra.

        Args:
            dato (str): La cadena de caracteres que representa la contraseña a invertir.

        Returns:
            None: La función no devuelve nada, ya que solo imprime el 
                resultado directamente en la pantalla.
        """
    for i in range(len(dato) - 1, -1, -1):
        print(f"{dato[i]}", end="")


def reporte_estadistico(dato: str) -> None:
    """
    Calcula y muestra en pantalla las estadísticas detalladas de la contraseña.

    Muestra la longitud total, los porcentajes que representan las letras, 
    números y símbolos sobre el total, y detecta si hay caracteres iguales 
    que aparezcan seguidos uno al lado del otro.

    Args:
        dato (str): La cadena de caracteres que representa la contraseña a analizar.

    Returns:
        None: La función no devuelve ningún valor, ya que su única tarea 
              es mostrar el reporte impreso en la consola.
    """

    longitud_total = 0
    porcentaje_letras = 0
    porcentaje_numeros = 0
    porcentaje_simbolos = 0
    caracteres_repetivos = 0

    for i in range(len(dato)):
        longitud_total = longitud_total + 1

    porcentaje_letras = contar_letras(dato) * 100 / longitud_total
    porcentaje_numeros = contar_numeros(dato) * 100 / longitud_total
    porcentaje_simbolos = contar_simbolos(dato) * 100 / longitud_total

    for i in range(1, len(dato)):
        if dato[i] == dato[i - 1]:
            caracteres_repetivos += 1
            print(f"el caracter {dato[i]} se repite")

    print(f"longitud total: {longitud_total}")
    print(f"\nporcentaje de letras: {porcentaje_letras:.2f}%")
    print(f"porcentaje de numeros: {porcentaje_numeros:.2f}%")
    print(f"porcentaje de simbolos: {porcentaje_simbolos:.2f}%")
    print(f"Caracteres repetidos consecutivosecutivamente: {caracteres_repetivos}")

def es_palindromo(dato: str) -> None:
    """
    Verifica si la contraseña se lee igual al derecho y al revés 
    recorriendo los caracteres de forma manual sin usar slicing.

    Usa un bucle que compara las letras de las puntas (la primera con la última, 
    la segunda con la penúltima) avanzando hacia el centro. Si encuentra 
    una diferencia, determina que no es palíndromo.

    Args:
        dato (str): La cadena de caracteres que representa la contraseña a verificar.

    Returns:
        None: La función no devuelve ningún valor, ya que muestra el 
              resultado directamente impreso en la consola.
    """

    if dato == dato[::-1]:
        print(f"es palindromo")
    else:
        print(f"no es palindromo")


def ordenar_caracteres(dato: str, orden: str) -> str:
    """
    Ordena los caracteres de la contraseña según el criterio elegido 
    (ascendente o descendente) de forma manual.

    Pasa la contraseña a una lista y aplica el algoritmo de ordenamiento burbuja 
    comparando los códigos ASCII. Si un elemento no cumple el orden, se usa 
    una variable auxiliar para intercambiarlo de lugar con su vecino. Al final, 
    vuelve a unir todo en una cadena de texto.

    Args:
        dato (str): La cadena de caracteres que representa la contraseña a ordenar.
        orden (str): El sentido del ordenamiento, puede ser "ascendente" o cualquier otro texto para descendente.

    Returns:
        str: Una nueva cadena de texto con los caracteres completamente ordenados.
    """

    caracteres = []
    resultado = ""

    if orden == "ascendente":

        for i in range(len(dato)):
            caracteres = caracteres + [dato[i]]

        n = len(caracteres)
        
        for i in range(n):
            for j in range(0, n - i - 1):
                if caracteres[j] > caracteres[j + 1]:
                    axuliar = caracteres[j]
                    caracteres[j] = caracteres[j + 1]
                    caracteres[j + 1] = axuliar

        for i in range(len(caracteres)):
            resultado = resultado + caracteres[i]
        return resultado
    else:
        for i in range(len(dato)):
            caracteres = caracteres + [dato[i]]

        n = len(caracteres)
       
        for i in range(n):
            for j in range(0, n - i - 1):
                if caracteres[j] < caracteres[j + 1]:
                    axuliar = caracteres[j]
                    caracteres[j] = caracteres[j + 1]
                    caracteres[j + 1] = axuliar

        for i in range(len(caracteres)):
            resultado = resultado + caracteres[i]
       
        return resultado
        