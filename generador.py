import random
import string

def generar_contrasena(longitud):
    if longitud < 4:
        raise ValueError("La longitud debe ser al menos 4 para incluir todos los tipos de caracteres.")

    mayusculas = string.ascii_uppercase
    minusculas = string.ascii_lowercase
    numeros = string.digits
    especiales = string.punctuation

    # Garantizar al menos un carácter de cada tipo
    contrasena = [
        random.choice(mayusculas),
        random.choice(minusculas),
        random.choice(numeros),
        random.choice(especiales)
    ]

    # Rellenar el resto de la contraseña
    todos = mayusculas + minusculas + numeros + especiales
    contrasena += random.choices(todos, k=longitud - 4)

    random.shuffle(contrasena)
    return ''.join(contrasena)

if __name__ == "__main__":
    try:
        longitud = int(input("Introduce la longitud de la contraseña: "))
        contrasena = generar_contrasena(longitud)
        print("Contraseña generada:", contrasena)
    except ValueError as e:
        print("Error:", e)