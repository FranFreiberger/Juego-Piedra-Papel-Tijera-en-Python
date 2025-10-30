nombre_1 = input("Ingrese el nombre del jugador 1: ")
nombre_2 = input("Ingrese el nombre del jugador 2: ")

puntaje_1 = 0
puntaje_2 = 0

while puntaje_1 < 2 and puntaje_2 < 2:
    jugador_1 = input(f"{nombre_1}, ¿Qué elegís? ¿Piedra, papel o tijera?: ").lower()
    jugador_2 = input(f"{nombre_2}, ¿Qué elegís? ¿Piedra, papel o tijera?: ").lower()

    condición_1 = jugador_1 == "piedra" and jugador_2 == "tijera"
    condición_2 = jugador_1 == "papel" and jugador_2 == "piedra"
    condición_3 = jugador_1 == "tijera" and jugador_2 == "papel"

    if jugador_1 == jugador_2:
        print("¡Empataron esta ronda!")
    elif condición_1 or condición_2 or condición_3:
        puntaje_1 += 1
        print(nombre_1, "ha ganado esta ronda") 
    else:
        puntaje_2 += 1
        print(nombre_2, "ha ganado esta ronda")

print("\n--- Resultado final ---")
if puntaje_1 > puntaje_2:
    print(f"¡{nombre_1} ganó el juego! ({puntaje_1} - {puntaje_2})")
else:
    print(f"¡{nombre_2} ganó el juego! ({puntaje_2} - {puntaje_1})")