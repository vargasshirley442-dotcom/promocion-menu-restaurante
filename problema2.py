# Problema 2 - Promoción en productos de un menú de restaurante

# Matriz:
# [Nombre del producto, Categoría, Precio base]

menu = [
    ["Hamburguesa Especial", "Comida Rapida", 18000],
    ["Pizza Familiar", "Comida Rapida", 35000],
    ["Gaseosa", "Bebidas", 5000],
    ["Jugo Natural", "Bebidas", 12000],
    ["Helado", "Postres", 8000],
    ["Torta de Chocolate", "Postres", 15000]
]

# Categoría objetivo y umbral
categoria_objetivo = "Postres"
umbral_precio = 10000

# Función para calcular el precio final
def calcular_precio_final(categoria, precio_base):
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        return precio_base - descuento
    else:
        return precio_base

# Informe final
print("PROMOCIÓN DEL MENÚ")
print("-" * 50)

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio base: $", precio_base)
    print("Precio final: $", round(precio_final, 2))
    print("-" * 50)