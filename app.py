from modulo import *

productos = {
    "P101": ["Cuaderno", "Papelería", 2490, True],
    "P102": ["Lápiz", "Papelería", 590, True],
    "P103": ["Botella", "Accesorios", 6990, False],
    "P104": ["Mochila", "Accesorios", 24990, True]
}

inventario = {
    "P101": [30, 15],
    "P102": [120, 50],
    "P103": [0, 10],
    "P104": [8, 25]
}

while True:

    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Stock por categoría")
    print("2. Buscar productos por rango de precio")
    print("3. Actualizar precio")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Mostrar productos")
    print("7. Salir")
    print("===================================")
    try:
        opcion = int(input("Seleccione una opción: "))
        if opcion < 1 or opcion > 7:
            print("Debe seleccionar una opción válida.")
            continue
    except:
        print("Debe seleccionar una opción válida.")
        continue
    if opcion == 1:
        categoria = input("Ingrese categoría: ")
        stock_categoria(categoria, productos, inventario)

    elif opcion == 2:
        while True:
            try:
                minimo = int(input("Precio mínimo: "))
                if minimo >= 0:
                    break
            except:
                pass
            print("Precio inválido.")
        while True:
            try:
                maximo = int(input("Precio máximo: "))
                if maximo >= minimo:
                    break
            except:
                pass
            print("Precio inválido.")
        buscar_precio(minimo, maximo, productos, inventario)

    elif opcion == 3:
        while True:
            codigo = input("Código: ").upper()
            if not buscar_codigo(codigo, productos):
                print("Código inexistente.")
            else:
                while True:
                    try:
                        nuevo = int(input("Nuevo precio: "))
                        if nuevo > 0:
                            break
                    except:
                        pass
                    print("Precio inválido.")
                actualizar_precio(codigo, nuevo, productos)
                print("Precio actualizado correctamente.")
            seguir = input("¿Desea actualizar otro? (S/N): ").lower()
            if seguir != "s":
                break

    elif opcion == 4:
        while True:
            codigo = input("Código: ").upper()
            if validar_codigo(codigo, productos):
                break
            print("Código inválido.")
        while True:
            nombre = input("Nombre: ")
            if validar_nombre(nombre):
                break
            print("Nombre inválido.")
        while True:
            categoria = input("Categoría: ")
            if validar_categoria(categoria):
                break
            print("Categoría inválida.")
        while True:
            precio = input("Precio: ")
            if validar_precio(precio):
                precio = int(precio)
                break
            print("Precio inválido.")
        while True:
            disponible = input("Disponible (S/N): ").lower()
            if validar_disponible(disponible):
                disponible = disponible == "s"
                break
            print("Opción inválida.")
        while True:
            stock = input("Stock: ")
            if validar_stock(stock):
                stock = int(stock)
                break
            print("Stock inválido.")
        while True:
            vendidos = input("Vendidos: ")
            if validar_vendidos(vendidos):
                vendidos = int(vendidos)
                break
            print("Cantidad inválida.")
        if agregar_producto(codigo, nombre, categoria,
                            precio, disponible,
                            stock, vendidos,
                            productos, inventario):
            print("Producto agregado correctamente.")
        else:
            print("No fue posible agregar el producto.")

    elif opcion == 5:
        codigo = input("Ingrese código a eliminar: ").upper()
        if eliminar_producto(codigo, productos, inventario):
            print("Producto eliminado correctamente.")
        else:
            print("Error, código inexistente.")

    elif opcion == 6:
        mostrar_productos(productos, inventario)
    else:
        print("Programa finalizado...")
        break