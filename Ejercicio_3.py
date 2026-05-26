# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):

    # Si el stock actual es menor al mínimo
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual

    # Si el stock es suficiente
    return 0


# Matriz:
# [Código, Nombre, Stock Actual, Stock Mínimo]

articulos = [
    ["A001", "Teclado", 5, 10],
    ["A002", "Mouse", 15, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "USB", 20, 15],
    ["A005", "Laptop", 2, 5]
]

print("===== LISTA DE PEDIDOS =====")

# Recorrer la matriz
for articulo in articulos:

    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Calcular cantidad a pedir
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    # Mostrar resultado
    print(f"Artículo: {nombre}")
    print(f"Cantidad a pedir: {cantidad_pedir}")
    print("----------------------------")