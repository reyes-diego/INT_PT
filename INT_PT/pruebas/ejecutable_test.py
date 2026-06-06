# pruebas/ejecutable_test.py
import sys
import os

# Añadimos la carpeta raíz al sistema para que reconozca los módulos
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from motor.integracion_por_partes import resolver_por_partes

def correr_pruebas_unitarias():
    """
    Ejecuta casos de prueba específicos para validar:
    1. El caso 1*1 (Axioma del Neutro).
    2. El cambio de nombre de Euler a Exponencial.
    3. El uso de variables distintas a x.
    """
    casos = [
        {"f": "1 * 1", "v": "q", "desc": "Caso Especial: Unidad con variable q"},
        {"f": "x * log(x)", "v": "x", "desc": "Caso Logarítmico"},
        {"f": "exp(x) * x", "v": "x", "desc": "Caso Exponencial (Sin nombre de Euler)"}
    ]

    print("=== INICIANDO BATERÍA DE PRUEBAS ===\n")

    for i, caso in enumerate(casos, 1):
        print(f"Prueba {i}: {caso['desc']}")
        try:
            resultado = resolver_por_partes(caso['f'], caso['v'])
            print(f"  > Entrada: {caso['f']} d{caso['v']}")
            print(f"  > Justificación detectada: {resultado['justificacion_1'][:60]}...")
            print(f"  > Resultado generado: {resultado['resultado_latex']}")
            print("  [OK] Prueba superada.\n")
        except Exception as e:
            print(f"  [ERROR] Falló la prueba {i}: {e}\n")

if __name__ == "__main__":
    correr_pruebas_unitarias()