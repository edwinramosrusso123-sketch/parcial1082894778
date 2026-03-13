def tiene_mayuscula(c): return any(x.isupper() for x in c)
def tiene_minuscula(c): return any(x.islower() for x in c)
def tiene_numero(c): return any(x.isdigit() for x in c)
def tiene_especial(c): return any(x in "!@#$%^&*" for x in c)
def longitud_valida(c): return 8 <= len(c) <= 20

def validar_contraseña(c):
    return (longitud_valida(c) and tiene_mayuscula(c) and
            tiene_minuscula(c) and tiene_numero(c) and
            tiene_especial(c))

while True:
    c = input("Contraseña: ")
    if validar_contraseña(c):
        print("Contraseña válida")
        break
    else:
        if not longitud_valida(c): print("Debe tener 8-20 caracteres")
        if not tiene_mayuscula(c): print("Falta mayúscula")
        if not tiene_minuscula(c): print("Falta minúscula")
        if not tiene_numero(c): print("Falta número")
        if not tiene_especial(c): print("Falta carácter especial !@#$%^&*")