"""Fase 5: cálculo de cantidades de reposición para un inventario."""


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve las unidades necesarias para alcanzar el stock mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def main():
    # Cada fila contiene: código, nombre, stock actual y stock mínimo.
    inventario = [
        ["A001", "Lápices", 12, 20],
        ["A002", "Cuadernos", 8, 8],
        ["A003", "Borradores", 15, 10],
        ["A004", "Marcadores", 0, 5],
        ["A005", "Carpetas", 2, 7],
    ]

    print("REPORTE DE REPOSICIÓN DE INVENTARIO")
    print("Artículo        Cantidad a pedir")
    print("--------------------------------")

    for articulo in inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<15} {cantidad}")


if __name__ == "__main__":
    main()
