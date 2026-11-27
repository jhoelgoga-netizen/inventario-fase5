def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def main():
    # Cada fila tiene el código, el nombre, el stock actual y el mínimo.
    inventario = [
        ["A001", "Cuadernos", 4, 10],
        ["A002", "Lápices", 15, 10],
        ["A003", "Borradores", 8, 8],
        ["A004", "Marcadores", 0, 6],
        ["A005", "Carpetas", 7, 9],
    ]

    print("Informe de reabastecimiento")
    for articulo in inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre}: {cantidad} unidades por pedir")


if __name__ == "__main__":
    main()
