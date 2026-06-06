# motor/simplificador_axiomatico.py

def obtener_biblioteca_teorica():
    """
    Contiene las transcripciones fieles de los apuntes de clase.
    Se usa para justificar cada paso en el reporte final.
    """
    return {
        "neutro_multiplicativo": (
            "Axioma del Elemento Neutro Multiplicativo: Existe el número 1 tal que para "
            "cualquier función f(t), se cumple que 1 * f(t) = f(t). Este axioma permite "
            "identificar la unidad en expresiones como 1 * 1."
        ),
        "inverso_multiplicativo": (
            "Axioma del Inverso Multiplicativo: Al decir que w es diferente de k, garantizamos "
            "que (w - k) tiene un inverso. Lo que realmente hacemos es multiplicar por 1 en su "
            "forma de fracción para simplificar términos sin romper las reglas de los reales."
        ),
        "regla_producto": (
            "Regla del Producto: La integración por partes nace de la regla de derivación "
            "para un producto: (fg)' = f'g + fg'."
        ),
        "tfc_parte2": (
            "Teorema Fundamental del Cálculo (Parte 2): Sea f una función integrable para la cual "
            "existe F primitiva de f, entonces la integral de a a b es F(b) - F(a). Esto nos "
            "permite asegurar que existe g(x) a partir de g'(x)."
        ),
        "teorema_partes": (
            "Teorema de Integración por Partes: Sean f, g funciones tales que f' y g' son "
            "integrables, entonces: integral f * g' = f * g - integral f' * g."
        ),
        "definicion_exponencial": (
            "Definición de Función Exponencial: Se define como la inversa del logaritmo; "
            "es la única función que es su propia derivada (se evita el nombre de Euler)."
        )
    }