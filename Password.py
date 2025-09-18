import re

def password (password):

    miss = []

    if len (password) < 8:
        miss.append("La contraseña debe tener minimo 8 caracteres")

    if not re.search(r"[A-Z]", password):
        miss.append("La contraseña debe tener minimo 1 letra mayusucla")

    if not re.search(r"[a-z]", password):
        miss.append("La contraseña debe tener minimo 1 letra miniscula")

    if not re.search(r"\d", password):
        miss.append("La contraseña debe tener minimo un numero")
        
    if not re.search(r"[^\w\s]", password):
        miss.append("La contraseña debe tener minimo 1 simbolo/caracter especial") 

    return miss

drowssap = input("Ingresa tu contraseña: ")
misses = password(drowssap)

if not misses:
    print("Contraseña válida.")
else:
    print(" Contraseña inválida. ", ", ".join(misses))


