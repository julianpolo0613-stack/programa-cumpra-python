#  calcular el subtotal de un producto
def calcular_subtotal(precio, cantidad):
    return precio * cantidad

# Lista  de productos
productos = [
    {"nombre": "Cuaderno", "precio": 5000, "cantidad": 2},
    {"nombre": "Lápiz", "precio": 2000, "cantidad": 3}
]

# Variable acumuladora para el total de la compra
total = 0

# Ciclo para recorrer la lista de productos
for producto in productos:
    nombre = producto["nombre"]
    precio = producto["precio"]
    cantidad = producto["cantidad"]
    
    # Validación de precio y cantidad (que sea entero mayor a 0 y precio >= 0)
    if precio < 0 or type(cantidad) != int or cantidad <= 0:
        print("Producto inválido")
        continue
        
    # Cálculo del subtotal usando la función y acumulación al total
    subtotal = calcular_subtotal(precio, cantidad)
    total = total + subtotal
    
    # Mostrar nombre y subtotal del producto
    print(f"{nombre}: {subtotal}")

# Mostrar el total de la compra fuera del ciclo
print(f"Total de compra: {total}")
