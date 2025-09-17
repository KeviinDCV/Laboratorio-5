# Juego de adivinanza

import random

def seleccionar_dificultad():
    print("\nNiveles:")
    print("1. Fácil (1-10, 5 intentos)")
    print("2. Medio (1-50, 7 intentos)")
    print("3. Difícil (1-100, 10 intentos)")
    
    while True:
        try:
            opcion = int(input("Elige nivel (1-3): "))
            if opcion == 1:
                return 1, 10, 5, "Fácil"
            elif opcion == 2:
                return 1, 50, 7, "Medio"
            elif opcion == 3:
                return 1, 100, 10, "Difícil"
            else:
                print("Opción inválida")
        except:
            print("Número inválido")

def juego():
    rango_min, rango_max, max_intentos, nivel = seleccionar_dificultad()
    numero_secreto = random.randint(rango_min, rango_max)
    
    print(f"\nNivel: {nivel}")
    print(f"Adivina el número entre {rango_min} y {rango_max}")
    print(f"Tienes {max_intentos} intentos")
    
    intentos = 0
    
    while intentos < max_intentos:
        try:
            intento = int(input(f"\nIntento {intentos + 1}: "))
            intentos += 1
            
            if intento == numero_secreto:
                print(f"¡FELICIDADES! Era {numero_secreto}")
                print(f"Lo lograste en {intentos} intento(s)")
                return True
            elif intento < numero_secreto:
                print("El número es MAYOR")
            else:
                print("El número es MENOR")
                
            if intentos < max_intentos:
                print(f"Te quedan {max_intentos - intentos} intento(s)")
                
        except:
            print("Número inválido")
    
    print(f"\nPerdiste. El número era {numero_secreto}")
    return False

def menu_principal():
    print("JUEGO DE ADIVINANZA")
    print("=" * 30)
    
    while True:
        print("\n1. Jugar")
        print("2. Salir")
        
        try:
            opcion = int(input("Opción: "))
            
            if opcion == 1:
                juego()
                if input("\n¿Jugar otra vez? (s/n): ").lower() != 's':
                    break
            elif opcion == 2:
                print("¡Hasta luego!")
                break
            else:
                print("Opción inválida")
        except:
            print("Opción inválida")

if __name__ == "__main__":
    menu_principal()
