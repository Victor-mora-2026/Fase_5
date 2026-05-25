# Nombre: Víctor Manuel Mora
# Grupo: 2133022_380
# Programa: Ingeniería Electrónica
# Código fuente: Autoría propia

# Paso 1: Matriz de inventario
#Formato: [código art, nombre, stock actual, stock mínimo]

Inventario = [["Art01", "Flexómetro 5m", 13, 15],
              ["Art02", "Escuadras 12 pulgadas", 3, 20],
              ["Art03", "Tiza industrial caja por 144 U/dades", 7, 20],
              ["Art04", "Rayador para metal en unidades", 70, 10],
              ["Art05", "Porta tiza industrial", 9, 12]
]

# Paso 2: Función
def calcular_pedido (stock_actual, stock_mínimo):
    """calcula la cantidad en pedir de un artículo de acuerdo al stock actual y el mínimo que se requiere.
    """

    if stock_actual < stock_mínimo:
        return stock_mínimo - stock_actual
    
    else:
        return 0
    
# Paso 3: Informe
print("=== Lista pedido reabastesimiento===\n")
for artículo in Inventario:
    código_art, nombre, stock_actual, stock_mínimo = artículo
    cantidad_pedir = calcular_pedido (stock_actual, stock_mínimo)
    print(f"Artículo: {nombre} cantidad solicitar: {cantidad_pedir} unidades")
    
    