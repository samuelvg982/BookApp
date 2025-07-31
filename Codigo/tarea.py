# Formulario de Usuario
print("=== Formulario de Usuario ===")

id_usuario = int(input("Ingrese el ID del usuario: "))  # Número entero
nombre_usuario = input("Ingrese el nombre del usuario: ")  # String
edad_usuario = int(input("Ingrese la edad del usuario: "))  # Número entero
correo_usuario = input("Ingrese el correo electrónico: ")  # String
activo_usuario = input("¿Está activo el usuario? (True/False): ").capitalize() == "True"  # Booleano

print("\nDatos del Usuario:")
print(f"ID: {id_usuario}")
print(f"Nombre: {nombre_usuario}")
print(f"Edad: {edad_usuario}")
print(f"Correo: {correo_usuario}")
print(f"Activo: {activo_usuario}")

# Formulario de Producto
print("\n=== Formulario de Producto ===")

id_producto = int(input("Ingrese el ID del producto: "))  # Número entero
nombre_producto = input("Ingrese el nombre del producto: ")  # String
precio_producto = float(input("Ingrese el precio del producto: "))  # Decimal
stock_producto = int(input("Ingrese la cantidad en stock: "))  # Número entero
disponible_producto = input("¿Está disponible el producto? (True/False): ").capitalize() == "True"  # Booleano

print("\nDatos del Producto:")
print(f"ID: {id_producto}")
print(f"Nombre: {nombre_producto}")
print(f"Precio: {precio_producto}")
print(f"Stock: {stock_producto}")
print(f"Disponible: {disponible_producto}")
