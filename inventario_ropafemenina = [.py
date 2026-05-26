inventario_ropafemenina = [
    ["JEAN-01", "jean bota recta", 3, 5],
    ["CHAL-02", "chaleco estilo vaquero", 10, 10],
    ["FALD-03", "falda de boleros", 1, 6],
    ["VEST-04", "vestido estampado", 4, 8],
    ["SHOR-05", "short playero", 2, 7]
]   
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        pedido = stock_minimo - stock_actual
    else:
        pedido = 0
    return pedido
for articulo in inventario_ropafemenina:
    codigo = articulo [0]
    nombre = articulo [1]
    stock_actual = articulo [2]
    stock_minimo = articulo [3]
    cantidad_pedido = calcular_pedido(stock_actual, stock_minimo)
    print("------------------------------------")
    print(f"Articulo:{nombre.upper()}") 
    print(f"Codigo: {codigo}")
    print(f"Pedido: {cantidad_pedido}")
    
    