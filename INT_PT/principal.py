import sys
from interfaz_usuario.menu_principal import validar_inicio, solicitar_integral, preguntar_continuar, limpiar_pantalla
from motor.integracion_por_partes import resolver_por_partes
from interfaz_usuario.generador_web import generar_reporte_integral

def ejecucion_principal():
    """
    Coordina el flujo lógico siguiendo las reglas de la documentación:
    1. Validación estricta S/N.
    2. Identificación de variable y función.
    3. Resolución manual (SymPy solo para derivadas).
    4. Generación de reporte con simbología directa.
    """
    
    # Condición de inicio estricta (Solo S o N)
    if not validar_inicio():
        sys.exit()

    ejecutando = True

    while ejecutando:
        try:
            # === NOTA PARA LA INTEGRACIÓN FINAL ===
            # Las siguientes dos líneas corresponden al menú de prueba.
            # Al integrar este módulo a la calculadora global, estas líneas 
            # deben eliminarse, ya que la 'funcion' y la 'variable' 
            # serán pasadas automáticamente por el identificador de métodos.
            funcion_usuario, variable_usuario = solicitar_integral()
            # ======================================

            print(f"\n[Calculando] Aplicando Teorema de Integración por Partes a la variable {variable_usuario}...")

            # Llamada al cerebro matemático (Motor)
            # Este motor aplica el Axioma del Neutro si recibe 1*1
            datos_resultado = resolver_por_partes(funcion_usuario, variable_usuario)

            # Llamada al visualizador web (Interfaz)
            # Este generador prohíbe el nombre de Euler y usa Estilo UNAM
            print("[Visualizador] Generando reporte formal con simbología directa...")
            generar_reporte_integral(datos_resultado)

            # Gestión de ciclo de vida (S/N para repetir)
            if not preguntar_continuar():
                ejecutando = False
            
        except Exception as e:
            print(f"\n[!] Ocurrió un error en el procesamiento: {e}")
            print("Por favor, verifique que la función esté escrita correctamente (ej: x * log(x))")
            if not preguntar_continuar():
                ejecutando = False

    print("\n¡Gracias por usar la Calculadora de CálculO")

if __name__ == "__main__":
    limpiar_pantalla()
    ejecucion_principal()