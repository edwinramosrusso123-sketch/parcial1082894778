inv = {}

def agregar():
    n = input("Nombre: ")
    c = int(input("Cantidad: "))
    p = float(input("Precio: "))
    if c>0 and p>0: inv[n] = [c,p]

def ver():
    for n,(c,p) in inv.items():
        print(n, c, p, "Total:", c*p)

def buscar():
    n = input("Producto: ")
    print(inv.get(n,"No existe"))

def actualizar():
    n = input("Producto: ")
    if n in inv: inv[n][0] = int(input("Nueva cantidad: "))

def eliminar():
    inv.pop(input("Eliminar: "), None)

while True:
    op = input("\n1 Agregar\n2 Ver\n3 Buscar\n4 Actualizar\n5 Eliminar\n6 Salir\n: ")
    if op=="1": agregar()
    elif op=="2": ver()
    elif op=="3": buscar()
    elif op=="4": actualizar()
    elif op=="5": eliminar()
    elif op=="6": break