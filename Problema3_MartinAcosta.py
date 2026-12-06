# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Estudiante: Martin Acosta Yasno
# Problema 3: Control de reabastecimiento de inventario mediante matrices y funciones


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta de unidades a solicitar para un artículo.
    Si el stock actual es menor al mínimo requerido, calcula la diferencia.
    De lo contrario, retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_informe_inventario(matriz_inventario):
    """
    Recorre la matriz de inventario y muestra el nombre de cada artículo
    junto con la cantidad exacta que debe solicitarse.
    """
    print("=" * 62)
    print("INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 62)
    print(f"{'Código':<10} | {'Artículo':<24} | {'Cantidad a pedir':>18}")
    print("-" * 62)

    for fila in matriz_inventario:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{codigo:<10} | {nombre:<24} | {cantidad_pedir:>18}")

    print("=" * 62)


def main():
    # Matriz de inventario: [Código, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-01", "Teclado mecánico", 12, 20],
        ["ART-02", "Mouse inalámbrico", 35, 30],
        ["ART-03", "Monitor 24 pulgadas", 5, 10],
        ["ART-04", "Cable HDMI 2m", 15, 15],
        ["ART-05", "Memoria USB 64GB", 8, 25],
        ["ART-06", "Audífonos de diadema", 18, 12]
    ]

    generar_informe_inventario(inventario)


if __name__ == "__main__":
    main()