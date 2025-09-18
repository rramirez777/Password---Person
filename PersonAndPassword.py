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



class Person:
    def __init__(self, nombre, correo, contraseña, ):
        self.nombre = nombre
        self.contraseña = contraseña
        self.correo = correo

    def __str__(self):
        return f"Nombre: {self.nombre} → Correo: ({self.correo}) → Contraseña: {self.contraseña}"
    

    @classmethod
    def Enter_Data(cls):
        nombre = input("Nombre: ").strip()
        correo = input("Correo: ").strip()
        
        while True:
            Contraseña = input("Contraseña: ").strip()
            misses = password(Contraseña)

            if not misses:
                break
            else:
                print(" Contraseña inválida. ", ", ".join(misses))
        return cls(nombre, correo, Contraseña)

 
if __name__ == "__main__":
    user = Person.Enter_Data()
    print("\nUsuario creado con éxito:")
    print(user)