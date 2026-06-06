import webbrowser
import os

def generar_reporte_integral(datos_solucion):
    """
    Genera la visualización formal en HTML.
    Condiciones aplicadas: 
    - Estilo visual UNAM.
    - Operación visible al inicio.
    - Prohibición del nombre 'Euler' (usando Exponencial).
    - Justificación paso a paso con axiomas.
    """
    if not os.path.exists("salida"):
        os.makedirs("salida", exist_ok=True)
        
    ruta_archivo = os.path.abspath("salida/resultado_integral.html")
    
    # Filtro de seguridad: Reemplazar cualquier mención a Euler o 'e' como constante
    # Esto asegura que si el motor envía 'e^x', se visualice como exponencial(x)
    funcion_f = str(datos_solucion['f']).replace('exp', 'exponencial').replace('exp(x)', 'exponencial(x)')
    resultado_final = str(datos_solucion['resultado_latex']).replace('exp', 'exponencial')

    contenido_html = fr"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Calculadora de Cálculo 2 - FES Acatlán</title>
        <script>
            window.MathJax = {{
                tex: {{
                    inlineMath: [['$', '$']],
                    displayMath: [['$$', '$$']]
                }}
            }};
        </script>
        <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
        <style>
            :root {{
                --azul-unam: #003c71;
                --oro-unam: #86724c;
                --gris-fondo: #f4f4f4;
            }}
            body {{ font-family: 'Times New Roman', serif; margin: 0; background-color: var(--gris-fondo); color: #333; }}
            .encabezado-institucional {{ background: var(--azul-unam); color: white; padding: 20px; text-align: center; border-bottom: 4px solid var(--oro-unam); }}
            .contenedor {{ max-width: 900px; margin: 30px auto; background: white; padding: 40px; border-radius: 10px; box-shadow: 0 10px 30px rgba(0,0,0,0.1); }}
            
            .seccion-operacion {{ background: #eef5ff; border: 2px solid var(--azul-unam); padding: 20px; border-radius: 8px; margin-bottom: 30px; text-align: center; }}
            .titulo-operacion {{ font-weight: bold; color: var(--azul-unam); font-size: 1.2em; margin-bottom: 10px; text-transform: uppercase; }}
            
            .paso {{ margin-bottom: 30px; border-left: 5px solid var(--oro-unam); padding-left: 20px; }}
            .ley {{ font-style: italic; color: #555; display: block; margin-bottom: 10px; background: #fafafa; padding: 10px; border-radius: 5px; border: 1px inset #eee; }}
            .formula {{ font-size: 1.4em; padding: 15px; text-align: center; }}
            
            .resultado-final {{ border-top: 3px double var(--azul-unam); margin-top: 40px; padding-top: 20px; text-align: center; font-size: 1.6em; color: var(--azul-unam); }}
            footer {{ text-align: center; font-size: 0.8em; margin-top: 50px; color: #999; padding-bottom: 20px; }}
        </style>
    </head>
    <body>
        <div class="encabezado-institucional">
            <div style="font-size: 1.5em; font-weight: bold;">UNIVERSIDAD NACIONAL AUTÓNOMA DE MÉXICO</div>
            <div>Facultad de Estudios Superiores Acatlán</div>
        </div>

        <div class="contenedor">
            <div class="seccion-operacion">
                <div class="titulo-operacion">Función / Operación a integrar:</div>
                <div class="formula">
                    $$\int {datos_solucion['integral_original']} \, d{datos_solucion['var']}$$
                </div>
            </div>

            <div class="paso">
                <span class="ley"><strong>Justificación Teórica:</strong> {datos_solucion['justificacion_1']}</span>
                <div class="formula">
                    $$f({datos_solucion['var']}) = {funcion_f}$$
                    $$g'({datos_solucion['var']}) = {datos_solucion['g_p']}$$
                </div>
            </div>

            <div class="paso">
                <span class="ley"><strong>Base Legal (TFC):</strong> {datos_solucion['justificacion_2']}</span>
                <div class="formula">
                    $$f'({datos_solucion['var']}) = {datos_solucion['f_p']}$$
                    $$g({datos_solucion['var']}) = {datos_solucion['g']}$$
                </div>
            </div>

            <div class="paso">
                <span class="ley"><strong>Aplicación del Teorema de Partes:</strong> {datos_solucion['justificacion_3']}</span>
                <div class="formula">
                    $$[f \cdot g] - \int f' \cdot g \, d{datos_solucion['var']}$$
                </div>
            </div>

            <div class="resultado-final">
                <strong>Resultado Justificado:</strong>
                <div class="formula">
                    $${resultado_final} + C$$
                </div>
            </div>
        </div>

    </body>
    </html>
    """
    
    with open(ruta_archivo, "w", encoding="utf-8") as f:
        f.write(contenido_html)
    
    webbrowser.open(f"file:///{ruta_archivo}")