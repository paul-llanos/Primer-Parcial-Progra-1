from validaciones import validacion_contraseña, contraseña_vacia
from analisis import (
    nivel_seguridad_contraseña,
    encontrar_caracter_canti_posi,
    mostrar_contraseña_invertida,
    reporte_estadistico, es_palindromo, ordenar_caracteres
)
from contadores import contar_numeros, contar_letras, contar_simbolos, contar_espacios

contraseña = ""
inicio = 0

print("=============================== \n")
print(f"BIENVENIDO AL SISTEMA DE PROCESAMIENTO DE CONTRASEÑAS")
print("\n===============================")

input("\nPresione Enter para continuar\n")

while inicio != 9:

    print("=============================== \n")
    print(f"\nMENU DE INICIO\n\n *elija la opcion que desee realizar (si es su primera vez debera marcar 1 primero)\n")
    print("=============================== \n")
    print("1. Ingresar una contraseña")
    print("2. Nivel de seguridad de contraseña")
    print("3. Contar y mostrar caracteres")
    print("4. Encontrar caracter y cantidad de veces que aparece en la contraseña")
    print("5. Mostrar contraseña invertida")
    print("6. Reporte estadístico de contraseña")
    print("7. verificar si es palindromo")
    print("8. Ordenar caracteres")
    print("9. Salir\n")

    inicio = int(input("ingrese el numero de la opcion que desea realizar: "))

    print("==========================================================================")
    if inicio == 1:
        

        print("No debe tener un espacio al inicio, almenos una letra y al menos 8 caracteres\n")
        contraseña = input("ingrese su contraseña: ")
        while validacion_contraseña(contraseña) == False:
            print(f"no debe tener un espacio al inicio, almenos una letra y al menos 8 caracteres\n")
            contraseña = input("ingrese su contraseña: ")
        print(f"\n¡¡felicidades!! su contraseña: {contraseña} Es valida \n")
    elif contraseña_vacia(contraseña) == True:
        print(f"\nPOR FAVOR PRIMERO DEBE INGRESAR UNA CONTRASEÑA\n")  

  
    elif inicio == 2:

        if nivel_seguridad_contraseña(contraseña) == 1:
            print(f"la contraseña que ingreso {contraseña} tiene un nivel de seguridad BAJO")
        elif nivel_seguridad_contraseña(contraseña) == 2:
            print(f"la contraseña que ingreso {contraseña} tiene un nivel de seguridad MEDIO")
        else:
            print(f"la contraseña que ingreso {contraseña} tiene un nivel de seguridad  FUERTE")

    elif inicio == 3:

        cantidad_numeros = contar_numeros(contraseña)
        cantidad_letras = contar_letras(contraseña)
        cantidad_simbolos = contar_simbolos(contraseña)
        cantidad_espacios = contar_espacios(contraseña)

        print(f"cantidad de numeros: {cantidad_numeros}")
        print(f"cantidad de letras: {cantidad_letras}")
        print(f"cantidad de simbolos: {cantidad_simbolos}")
        print(f"cantidad de espacios: {cantidad_espacios}")

    elif inicio == 4:
        caracter = input("ingrese el caracter que desea buscar: ")
        cantidad = encontrar_caracter_canti_posi(contraseña, caracter)
        print(f"El caracter {caracter} aparece {cantidad} veces en la contraseña")
    
    elif inicio == 5:
        print(f"\nla contraseña {contraseña} invertida queda asi: \n")
        mostrar_contraseña_invertida(contraseña)
    
    elif inicio == 6:
        reporte_estadistico(contraseña)
    
    elif inicio == 7:
        es_palindromo(contraseña)
    
    elif inicio == 8:
        modo_ordenado = input("ingrese el modo de ordenamiento (ascendente o descendente): ")
        contra_ordenada = ordenar_caracteres(contraseña, modo_ordenado)
        
        print(f"\nla contraseña {contraseña} ordenada de manera {modo_ordenado} queda asi: {contra_ordenada} \n")
        

    input("\nPresione Enter para volver al menú...")
   
else:
    print("GRACIAS POR USAR NUESTRO SISTEMA!!!")
