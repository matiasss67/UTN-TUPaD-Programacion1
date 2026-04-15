#Trabajo Práctico Integrador - Repetitivas, Condicionales y Secuenciales.

#1-) "Caja del kiosco"

Nombre_cliente = input ("Nombre: ")
while Nombre_cliente.isalpha() == False:
    Nombre_cliente = input ("Vuelve a introducir el nombre: ")
Productos_comprar = input ("Introduzca la cantidad de productos a comprar: ")
while Productos_comprar.isdigit () == False:
    Productos_comprar = int(input ("Vuelva a introducir la cantidad de productos: "))
Productos_comprar = int (Productos_comprar)
precio_con_descuento = 0
precio_total = 0
for x in range (1, int(Productos_comprar)+1):
    precio = input (f"Precio del producto {x}: ")
    while precio.isdigit () == False:
        precio = input ("Error, introduzca el precio nuevamente: ") 
    precio = int (precio)
    precio_total += precio

    while True:
        descuento = input("Descuento (S/N): ").lower()
        if descuento == "s" or descuento == "n":
            break
        else:
            print("Error: ingrese 'S' o 'N'.")
    
    if descuento == "s":
        precio_desc = precio * 0.9
    else:
        precio_desc = precio
    
    precio_con_descuento += precio_desc
precio_con_descuento = int(precio_con_descuento)
    
Ahorro = precio_total - precio_con_descuento
Promedio = precio_con_descuento / Productos_comprar
    
print (f"Cliente: {Nombre_cliente} \nCantidad de productos: {Productos_comprar}\n")
print (f"Precio total sin descuentos: {precio_total}")
print (f"Total con descuentos: {precio_con_descuento:.2f}")
print (f"Ahorro: {Ahorro:.2f}")
print (f"Promedio entre productos: {Promedio:.2f}")






    