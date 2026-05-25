# Nombre del estudiante: Ronald David Cabrera Astudillo
# Grupo: 213022_671
# Programa: Ingeniería Industrial
# Código fuente: Autoría propia

def determinar_cantidad_a_pedir(stock_actual, stock_minimo_requerido):
    """
    Determina la cantidad exacta que debe ser solicitada para un artículo.

    Si el Stock Actual es menor al Stock Mínimo Requerido, la cantidad a pedir
    corresponde a la diferencia entre el Stock Mínimo Requerido y el Stock Actual.

    Si el Stock Actual es suficiente, es decir, mayor o igual al Stock Mínimo
    Requerido, la cantidad a pedir será cero.
    """
    if stock_actual < stock_minimo_requerido:
        cantidad_a_pedir = stock_minimo_requerido - stock_actual
    else:
        cantidad_a_pedir = 0

    return cantidad_a_pedir


# Matriz de inventario:
# [Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido]
inventario = [
    ["A001", "Arroz", 15, 25],
    ["A002", "Aceite", 8, 12],
    ["A003", "Azúcar", 20, 18],
    ["A004", "Café", 5, 10],
    ["A005", "Harina", 30, 30],
    ["A006", "Pasta", 7, 15],
    ["A007", "Lentejas", 14, 20],
    ["A008", "Sal", 25, 10],
    ["A009", "Frijol", 9, 18]
]

print("AUDITORÍA DE INVENTARIO Y REABASTECIMIENTO")
print("=" * 85)
print("Estructura de la matriz: [Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido]")
print("=" * 85)

print(f"{'Código':<10}{'Nombre':<15}{'Stock Actual':<15}{'Stock Mínimo':<18}{'Cantidad a pedir'}")
print("-" * 85)

total_articulos_evaluados = 0
total_articulos_a_reabastecer = 0
total_unidades_a_solicitar = 0

for articulo in inventario:
    codigo_articulo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo_requerido = articulo[3]

    cantidad_a_pedir = determinar_cantidad_a_pedir(
        stock_actual,
        stock_minimo_requerido
    )

    total_articulos_evaluados += 1
    total_unidades_a_solicitar += cantidad_a_pedir

    if cantidad_a_pedir > 0:
        total_articulos_a_reabastecer += 1

    print(
        f"{codigo_articulo:<10}"
        f"{nombre:<15}"
        f"{stock_actual:<15}"
        f"{stock_minimo_requerido:<18}"
        f"{cantidad_a_pedir}"
    )

print("=" * 85)
print("LISTA DE PEDIDOS A SOLICITAR")
print("-" * 85)

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo_requerido = articulo[3]

    cantidad_a_pedir = determinar_cantidad_a_pedir(
        stock_actual,
        stock_minimo_requerido
    )

    if cantidad_a_pedir > 0:
        print(f"Artículo: {nombre} | Cantidad exacta a solicitar: {cantidad_a_pedir} unidades")

print("=" * 85)
print("RESUMEN FINAL DE AUDITORÍA")
print(f"Total de artículos evaluados: {total_articulos_evaluados}")
print(f"Artículos que requieren reabastecimiento: {total_articulos_a_reabastecer}")
print(f"Total de unidades a solicitar: {total_unidades_a_solicitar}")
print("Auditoría de inventario finalizada correctamente.")