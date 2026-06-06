import os

def limpiar_pantalla():
    """Limpia la consola según el sistema operativo."""
    os.system('cls' if os.name == 'nt' else 'clear')

def validar_inicio():
    """
    Pregunta al usuario si desea iniciar el programa.
    Solo acepta 'S' o 'N'. Cualquier otra entrada genera error y repetición.
    """
    while True:
        print("==============================================")
        print("   CALCULADORA DE INTEGRACIÓN POR PARTES")
        print("==============================================")
        opcion = input("¿Desea iniciar la ejecución del programa? (S/N): ").strip().upper()
        
        if opcion == 'S':
            return True
        elif opcion == 'N':
            print("\nSaliendo del programa. ¡Buen día!")
            return False
        else:
            print("\n[!] ERROR: Entrada no válida.")
            print(f"Usted ingresó: '{opcion}'")
            print("Por favor, ingrese únicamente la letra 'S' para Sí o 'N' para No.\n")

def solicitar_integral():
    """
    Solicita la función a integrar al usuario.
    NOTA PARA INTEGRACIÓN FINAL: 
    Estas líneas son exclusivas para las pruebas de este módulo. 
    Al integrar este código a la calculadora grande, este método 
    debe eliminarse o comentarse, ya que la integral vendrá 
    directamente del identificador de métodos global.
    """
    print("\n--- MENÚ DE PRUEBAS TEMPORAL ---")
    integral = input("Ingrese la función a resolver (ejemplo: x * log(x)): ")
    variable = input("Ingrese la variable de integración (ejemplo: x o q): ")
    return integral, variable

def preguntar_continuar():
    """Pregunta si se desea realizar otro cálculo después de mostrar el resultado."""
    while True:
        opcion = input("\n¿Desea realizar otro cálculo de integración por partes? (S/N): ").strip().upper()
        if opcion == 'S':
            limpiar_pantalla()
            return True
        elif opcion == 'N':
            print("\nFinalizando módulo de integración. Regresando al menú principal...")
            return False
        else:
            print("[!] Por favor, responda con 'S' o 'N'.")

# Este bloque es solo para probar el archivo de forma independiente
if __name__ == "__main__":
    if validar_inicio():
        f, v = solicitar_integral()
        print(f"\nProcesando: integral de {f} respecto a d{v}...")