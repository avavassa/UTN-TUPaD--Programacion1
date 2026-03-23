################################################
# EJERCICIO 1 - "Caja del Kiosco"              #
################################################

total_sin_descuentos = 0
total_con_descuentos = 0

# pide nombre de cliente y valida
nombre = input("Ingrese nombre de cliente: ")
while not nombre.isalpha():
    nombre = input("Ingrese nombre válido (únicamente letras): ")

# solicita cantidad de productos
cantidad_productos = (input("Ingrese cantidad de productos: "))
while not cantidad_productos.isdigit(): # valida que solo se ingresen numeros
    cantidad_productos = (input("Ingrese cantidad de productos en números enteros positivos: "))
while int(cantidad_productos) <= 0: # valida cantidad positiva
    cantidad_productos = int(input("Ingrese una cantidad positiva: "))

cantidad_productos = int(cantidad_productos) # castea string a numero entero

# solicita precio y valida
for i in range(int(cantidad_productos)):
    precio = input(f"Indique el precio del producto {i+1}: ")
    while not precio.isdigit():
        precio = input("Por favor, indique el precio del producto en números enteros positivos: ")
    while int(precio) <= 0:
        precio = int(input("Ingrese una cantidad positiva: "))
    precio = int(precio)
    
    # pregunta por el descuento
    tiene_descuento = input("Indique si el producto tiene descuento (S/N): ").lower()
    while not (tiene_descuento == 'n' or tiene_descuento == 's'):
        tiene_descuento = input("Indique si el producto tiene descuento (S/N): ").lower()
    
    # calculo de subtotal
    total_sin_descuentos += precio

    if tiene_descuento == 's': # aplica descuento
        precio *= 0.9
    
    total_con_descuentos += precio

# Muestra resumen total
print(f"""
    Cliente: {nombre}
    Total sin descuentos: ${total_sin_descuentos}
    Total con descuentos: ${total_con_descuentos}
    Ahorro total: ${(total_sin_descuentos - total_con_descuentos):.2f}
    Promedio: ${(total_con_descuentos/cantidad_productos):.2f}
    """)