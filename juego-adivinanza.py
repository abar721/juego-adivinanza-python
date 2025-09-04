import random


numero_secreto = random.randint(1,100)
cant_intentos = 0
cant_max_intentos = 10

adivinado = False
print("¡Bienvenido al juego de adivinanza!")
while not adivinado:
    if not cant_intentos < cant_max_intentos:
        print("¡GAME OVER! No has podido adivinar dentro de los 5 intentos")
        break

    entrada = input ("introduce un número entre 1 y 99: ") 
    numero = int(entrada)

    if numero < numero_secreto:
        print("El número es mayor al ingresado")
    elif numero > numero_secreto:
        print("El número es menor al ingresado")
        cant_intentos += 1
        print("te quedan", cant_max_intentos - cant_intentos, "intentos")
    else:
        print("FELICITACIONES ¡Has adivinado el número! en ", cant_intentos + 1, "intentos")
        adivinado = True



