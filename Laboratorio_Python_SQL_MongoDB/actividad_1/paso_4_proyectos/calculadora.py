# Calculadora básica

import math

def mostrar_menu():
    print("\n" + "="*30)
    print("CALCULADORA")
    print("="*30)
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Potencia")
    print("6. Raíz cuadrada")
    print("7. Ver historial")
    print("8. Salir")

def obtener_numero(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except:
            print("Número inválido")

def calculadora():
    historial = []
    
    while True:
        mostrar_menu()
        
        try:
            opcion = int(input("Opción: "))
            
            if opcion == 8:
                print("¡Hasta luego!")
                break
            
            elif opcion == 7:
                if historial:
                    print("\nHistorial:")
                    for i, op in enumerate(historial, 1):
                        print(f"{i}. {op}")
                else:
                    print("Historial vacío")
            
            elif opcion in [1, 2, 3, 4, 5]:
                a = obtener_numero("Primer número: ")
                b = obtener_numero("Segundo número: ")
                
                if opcion == 1:
                    resultado = a + b
                    operacion = f"{a} + {b} = {resultado}"
                elif opcion == 2:
                    resultado = a - b
                    operacion = f"{a} - {b} = {resultado}"
                elif opcion == 3:
                    resultado = a * b
                    operacion = f"{a} × {b} = {resultado}"
                elif opcion == 4:
                    if b != 0:
                        resultado = a / b
                        operacion = f"{a} ÷ {b} = {resultado}"
                    else:
                        print("Error: División por cero")
                        continue
                elif opcion == 5:
                    resultado = a ** b
                    operacion = f"{a}^{b} = {resultado}"
                
                print(f"Resultado: {operacion}")
                historial.append(operacion)
                
            elif opcion == 6:
                numero = obtener_numero("Número: ")
                if numero >= 0:
                    resultado = math.sqrt(numero)
                    operacion = f"√{numero} = {resultado}"
                    print(f"Resultado: {operacion}")
                    historial.append(operacion)
                else:
                    print("Error: Número negativo")
            
            else:
                print("Opción inválida")
                
        except:
            print("Opción inválida")

if __name__ == "__main__":
    print("Calculadora iniciada")
    calculadora()
