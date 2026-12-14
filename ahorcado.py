# FUNCION 1: INGRESAR LA PALABRA SECRETA

def ingresar_palabra():

    while True:

        palabra = input("Ingrese la palabra secreta: ").strip().lower()

        if palabra.isalpha():
            return palabra

        else:
            print("Error: ingrese una palabra valida.")


# FUNCION 2: VERIFICAR LA LETRA INGRESADA

def verificar_letra(letra, palabra_secreta):

    if letra in palabra_secreta:
        print("Letra correcta")
        return True

    else:
        print("Letra incorrecta")
        return False


# FUNCION 3: MOSTRAR LA PALABRA OCULTA

def mostrar_palabra(palabra_secreta, letras_adivinadas):

    terminar_juego = True

    for letra in palabra_secreta:

        if letra in letras_adivinadas:
            print(letra, end=" ")

        else:
            print("_", end=" ")
            terminar_juego = False

    print()

    return terminar_juego


# FUNCION 4: DESARROLLO PRINCIPAL DEL JUEGO

def jugar_ahorcado():

    letras_adivinadas = []
    intentos = 6

    print("BIENVENIDO AL JUEGO DEL AHORCADO")

    palabra_secreta = ingresar_palabra()

    print("\nComienza el juego")

    while intentos > 0:

        letra = input("\nAdivina una letra: ").strip().lower()

        
        if len(letra) != 1 or not letra.isalpha():
            print("Ingrese solamente una letra.")
            continue

        
        if letra in letras_adivinadas:
            print("Ya ingresaste esta letra.")
            continue

        letras_adivinadas.append(letra)

        
        if not verificar_letra(letra, palabra_secreta):
            intentos = intentos - 1
            print("Intentos restantes:", intentos)

        
        terminar_juego = mostrar_palabra(
            palabra_secreta,
            letras_adivinadas
        )

        
        if terminar_juego:
            print("\n¡Ganaste!")
            break

    
    if intentos == 0:
        print("\nPerdiste. La palabra era:", palabra_secreta)


# INICIO DEL PROGRAMA

if __name__ == "__main__":
    jugar_ahorcado()
