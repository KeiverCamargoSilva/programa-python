# Keiver Alejandro Camargo Silva
menu = [
    ["Hamburguesa Especial", "Comida Rápida", 28000],
    ["Pizza Familiar", "Comida Rápida", 45000],
    ["Ensalada César", "Saludable", 35000],
    ["Salmón a la Plancha", "Mariscos", 52000],
    ["Jugo Natural", "Bebidas", 12000],
    ["Pasta Alfredo", "Italiana", 38000]
]

# Categoría objetivo para aplicar descuento
categoria_objetivo = "Saludable"

# Umbral mínimo del precio
umbral = 30000


# Calcular el descuento si aplica
def calcular_precio_final(categoria, precio):

    if categoria == categoria_objetivo and precio > umbral:
        descuento = precio * 0.15
        precio_final = precio - descuento
    else:
        precio_final = precio

    return precio_final


# Imprimir
print("====== MENÚ DEL RESTAURANTE ======\n")

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Se llama a la función
    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio Base: $", precio_base)
    print("Precio Final: $", precio_final)

    # Mostrar si tuvo descuento
    if precio_final < precio_base:
        print("Descuento del 15% aplicado por ser categoría 'Saludable' y precio mayor a $30,000.")

    print("----------------------------------")