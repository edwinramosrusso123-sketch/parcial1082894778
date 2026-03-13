def total_caracteres(t): return len(t)
def total_palabras(t): return len(t.split())
def total_oraciones(t): return sum(t.count(x) for x in ".!?")
def palabra_larga(t): return max(t.split(), key=len)
def palabra_corta(t): return min(t.split(), key=len)

def vocales(t):
    return sum(1 for c in t.lower() if c in "aeiou")

def consonantes(t):
    return sum(1 for c in t.lower() if c.isalpha() and c not in "aeiou")

texto = input("Ingrese un texto: ")

if texto.strip() == "":
    print("El texto no puede estar vacío")
else:
    print("\nEstadísticas:")
    print("Caracteres:", total_caracteres(texto))
    print("Palabras:", total_palabras(texto))
    print("Oraciones:", total_oraciones(texto))
    print("Palabra más larga:", palabra_larga(texto))
    print("Palabra más corta:", palabra_corta(texto))
    print("Vocales:", vocales(texto))
    print("Consonantes:", consonantes(texto))