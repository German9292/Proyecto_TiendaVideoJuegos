from datetime import datetime

NOMBRE_ARCHIVO = "videojuegos.txt"

def cargar_videojuegos():
    video_juegos = []
    try:
        with open(NOMBRE_ARCHIVO, "r", encoding="utf-8") as archivo:
            lineas = archivo.readlines()

        for linea in lineas:
            partes = linea.strip().split("|")

            if len(partes) == 5:
                video_juego = {
                    "codigo": partes[0],
                    "nombre": partes[1],
                    "plataforma": partes[2],
                    "precio": float(partes[3]),
                    "cantidad": int(partes[4])
                }
                video_juegos.append(video_juego)

    except FileNotFoundError:
        pass
    return video_juegos

def guardar_videojuegos(video_juegos):
    with open(NOMBRE_ARCHIVO, "w", encoding="utf-8") as archivo:
        for video_juego in video_juegos:
            linea = f"{video_juego['codigo']}|{video_juego['nombre']}|{video_juego['plataforma']}|{video_juego['precio']}|{video_juego['cantidad']}\n"
            archivo.write(linea)

def agregar_videojuego():
    video_juegos = cargar_videojuegos()
    codigo = input("Ingrese el código del videojuego: ").strip()

    if codigo == "":
        print("Debe ingresar un código.")
        return

    for video_juego in video_juegos:
        if video_juego["codigo"].lower() == codigo.lower():
            print("El código ya existe.")
            return
        
    nombre = input("Ingrese el nombre del videojuego: ").strip()
    plataforma = input("Ingrese la Plataforma: ").strip()

    try:
        precio = float(input("Ingrese el precio del videojuego: ").strip())
        cantidad = int(input("Ingrese la cantidad en stock: ").strip())
    except ValueError:
        print("Precio y cantidad deben ser números.")
        return
    if precio < 0 or cantidad < 0:
        print("Precio y cantidad no pueden ser negativos.")
        return
    nuevo_videojuego = {
        "codigo": codigo,
        "nombre": nombre,
        "plataforma": plataforma,
        "precio": precio,
        "cantidad": cantidad
    }
    video_juegos.append(nuevo_videojuego)
    guardar_videojuegos(video_juegos)
    print("Videojuego agregado con éxito.")

def mostrar_videojuegos():
    video_juegos = cargar_videojuegos()
    if len(video_juegos) == 0:
        print("No hay videojuegos registrados.")
        return
    
    print("\n ---INVENTARIO ---")

    for video_juego in video_juegos:
        print(f"Código: {video_juego['codigo']}")
        print(f"Nombre: {video_juego['nombre']}")
        print(f"Plataforma: {video_juego['plataforma']}")
        print(f"Precio: ${video_juego['precio']:.2f}")
        print(f"Cantidad en stock: {video_juego['cantidad']}")

def buscar_videojuego():
    video_juegos = cargar_videojuegos()
    codigo = input("Ingrese el código del videojuego a buscar: ").strip()

    for video_juego in video_juegos:
        if video_juego["codigo"].lower() == codigo.lower():
            print(f"Código: {video_juego['codigo']}")
            print(f"Nombre: {video_juego['nombre']}")
            print(f"Plataforma: {video_juego['plataforma']}")
            print(f"Precio: ${video_juego['precio']:.2f}")
            print(f"Cantidad en stock: {video_juego['cantidad']}")
            return
    print("Videojuego no encontrado.")

def actualizar_precio():
    video_juegos = cargar_videojuegos()
    codigo = input("Ingrese el código del videojuego para actualizar el precio: ").strip()

    for video_juego in video_juegos:
        if video_juego["codigo"].lower() == codigo.lower():
            try:
                nuevo_precio = float(input("Ingrese el nuevo precio: ").strip())
                if nuevo_precio < 0:
                    print("El precio no puede ser negativo.")
                    return
                video_juego["precio"] = nuevo_precio
                guardar_videojuegos(video_juegos)
                print("Precio actualizado con éxito.")
                return
            except ValueError:
                print("Debe ingresar un número válido para el precio.")
                return
    print("Videojuego no encontrado.")

def registrar_venta():
    video_juegos = cargar_videojuegos()
    codigo = input("Ingrese el código del videojuego vendido: ").strip()

    for video_juego in video_juegos:
        if video_juego["codigo"].lower() == codigo.lower():
            try:
                cantidad_vendida = int(input("Ingrese la cantidad vendida: ").strip())
                if cantidad_vendida < 0:
                    print("La cantidad vendida no puede ser negativa.")
                    return
                if cantidad_vendida > video_juego["cantidad"]:
                    print("La cantidad solicitada supera el stock disponible.")
                    return
                video_juego["cantidad"] -= cantidad_vendida
                guardar_videojuegos(video_juegos)
                print("Venta registrada con éxito.")
                return
            except ValueError:
                print("Debe ingresar un número válido para la cantidad.")
                return
    print("Videojuego no encontrado.")

def mostrar_estadisticas():
    video_juegos = cargar_videojuegos()
    total_videojuegos = len(video_juegos)
    total_stock = sum(video_juego["cantidad"] for video_juego in video_juegos)
    valor_total_inventario = sum(video_juego["precio"] * video_juego["cantidad"] for video_juego in video_juegos)

    print("\n ---ESTADÍSTICAS DEL INVENTARIO---")
    print(f"Total de videojuegos registrados: {total_videojuegos}")
    print(f"Total de unidades en stock: {total_stock}")
    print(f"Valor total del inventario: ${valor_total_inventario:.2f}")

def eliminar_videojuego():
    video_juegos = cargar_videojuegos()
    codigo = input("Ingrese el código del videojuego a eliminar: ").strip()

    for i, video_juego in enumerate(video_juegos):
        if video_juego["codigo"].lower() == codigo.lower():
            confirmacion = input(f"¿Está seguro que desea eliminar el videojuego '{video_juego['nombre']}'? (s/n): ").strip().lower()
            if confirmacion == "s":
                video_juegos.pop(i)
                guardar_videojuegos(video_juegos)
                print("Videojuego eliminado con éxito.")
            else:
                print("Eliminación cancelada.")
            return
    print("Videojuego no encontrado.")

def mostrar_menu():
    print("\n===== TIENDA DE VIDEOJUEGOS =====")
    print("1. Agregar videojuego")
    print("2. Mostrar inventario")
    print("3. Buscar videojuego por código")
    print("4. Actualizar precio")
    print("5. Registrar venta")
    print("6. Mostrar estadísticas")
    print("7. Eliminar videojuego")
    print("8. Salir")


def ejecutar_programa():
    opcion = ""

    while opcion != "8":
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_videojuego()
        elif opcion == "2":
            mostrar_videojuegos()
        elif opcion == "3":
            buscar_videojuego()
        elif opcion == "4":
            actualizar_precio()
        elif opcion == "5":
            registrar_venta()
        elif opcion == "6":
            mostrar_estadisticas()
        elif opcion == "7":
            eliminar_videojuego()
        elif opcion == "8":
            print("Fin del programa.")
        else:
            print("Ingrese una opción válida.")

ejecutar_programa()