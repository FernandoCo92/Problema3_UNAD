"""Calcula la cantidad que se debe solicitar para cada artículo."""

# Matriz: código, nombre, stock actual y stock mínimo requerido.
inventario = [
    ["A001", "Arroz 1 kg", 12, 20],
    ["A002", "Aceite 900 ml", 18, 15],
    ["A003", "Azúcar 1 kg", 4, 12],
    ["A004", "Leche 1 litro", 9, 10],
    ["A005", "Pasta 500 g", 25, 18],
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Retorna el faltante para llegar al mínimo, o cero si alcanza."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


print("REPORTE DE REABASTECIMIENTO")
print("-" * 57)
print(f"{'Artículo':<22}{'Stock actual':>14}{'Cantidad a pedir':>21}")
print("-" * 57)

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_a_pedir = calcular_cantidad_a_pedir(
        stock_actual, stock_minimo
    )

    print(f"{nombre:<22}{stock_actual:>14}{cantidad_a_pedir:>21}")
