
def validar_codigo(codigo, productos):
    if codigo.strip() == "":
        return False
    if codigo.upper() in productos:
        return False
    return True


def validar_nombre(nombre):
    return nombre.strip() != ""

def validar_categoria(categoria):
    return categoria.strip() != ""

def validar_precio(precio):
    try:
        precio = int(precio)
        return precio > 0
    except:
        return False

def validar_disponible(opcion):
    return opcion.lower() in ("s", "n")

def validar_stock(stock):
    try:
        stock = int(stock)
        return stock >= 0
    except:
        return False

def validar_vendidos(vendidos):
    try:
        vendidos = int(vendidos)
        return vendidos >= 0
    except:
        return False

def buscar_codigo(codigo, productos):
    codigo = codigo.upper()
    for c in productos:
        if c.upper() == codigo:
            return True
    return False

def actualizar_precio(codigo, nuevo_precio, productos):
    codigo = codigo.upper()
    for c in productos:
        if c.upper() == codigo:
            productos[c][2] = nuevo_precio
            return True
    return False

def stock_categoria(categoria, productos, inventario):
    total = 0
    for codigo in productos:
        if productos[codigo][1].lower() == categoria.lower():
            total += inventario[codigo][0]
    print("Stock total:", total)

def buscar_precio(precio_min, precio_max, productos, inventario):
    lista = []
    for codigo in productos:
        precio = productos[codigo][2]
        stock = inventario[codigo][0]
        if precio_min <= precio <= precio_max and stock > 0:
            lista.append((productos[codigo][0], codigo))
    lista.sort()

    if len(lista) == 0:
        print("Error, no existen productos en ese rango.")
    else:
        for nombre, codigo in lista:
            print(f"{nombre}--{codigo}")

def agregar_producto(codigo, nombre, categoria,
                    precio, disponible,
                    stock, vendidos,
                    productos, inventario):

    if codigo in productos:
        return False
    productos[codigo] = [
        nombre,
        categoria,
        precio,
        disponible
    ]
    inventario[codigo] = [
        stock,
        vendidos
    ]
    return True

def eliminar_producto(codigo, productos, inventario):

    codigo = codigo.upper()
    for c in list(productos.keys()):
        if c.upper() == codigo:
            del productos[c]
            del inventario[c]
            return True
    return False

def mostrar_productos(productos, inventario):
    for codigo in productos:
        print("CODIGO:", codigo)
        print("-" * 25)
        print("Nombre:", productos[codigo][0])
        print("Categoría:", productos[codigo][1])
        print("Precio: $", productos[codigo][2])
        print("Disponible:", productos[codigo][3])
        print("Stock:", inventario[codigo][0])
        print("Vendidos:", inventario[codigo][1])
        print("-" * 25)