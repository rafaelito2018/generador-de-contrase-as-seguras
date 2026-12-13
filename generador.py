import random
import string
# UNIDAD 4 - LAMBDA
es_valida = lambda largo: 4 <= largo <= 32

def generar_contrasena(largo, usar_mayus, usar_numeros, usar_simbolos):
    caracteres = string.ascii_lowercase
    if usar_mayus:
        caracteres += string.ascii_uppercase
    if usar_numeros:
        caracteres += string.digits
    if usar_simbolos:
        caracteres += "!@#$%&*"
      # UNIDAD 4 - PROGRAMACION FUNCIONAL: Comprension de listas
        contrasena = "".join([random.choice(caracteres) for _ in range(largo)])

        return contrasena

def evaluar_fuerza(contrasena):
    puntaje = 0
  # TEMA 4 - CONDICIONAL: Decide si es Fuerte, Media o Debil segun el puntaje
    if len(contrasena) >= 12:
        puntaje += 2
    elif len(contrasena) >= 8:
        puntaje += 1
    if any(c.isupper() for c in contrasena):
        puntaje += 1
    if any(c.isdigit() for c in contrasena):
        puntaje += 1
    if any(c in "!@#$%&*" for c in contrasena):
        puntaje += 1
    if puntaje >= 4:
        return "Fuerte"
    elif puntaje >= 2:
        return "Media"
    else:
        return "Debil"

def main():
# TEMA 5 - REPETITIVA: Repite el menu hasta que el usuario elija Salir (3)
    while True:
        print("\n--- GENERADOR DE CONTRASENAS ---")
        print("1. Generar contrasena")
        print("2. Ver historial guardado")
        print("3. Salir")
        opcion = input("Elige una opcion: ")
        if opcion == "1":
            largo = int(input("Largo (ej: 12): "))
    # PASO 3 - VALIDAR: Debe estar entre 4 y 32
            if largo < 4 or largo > 32:
                print("Error: La longitud debe estar entre 4 y 32")
                continue
            mayus = input("Mayusculas? (s/n): ").lower() == "s"
            numeros = input("Numeros? (s/n): ").lower() == "s"
            simbolos = input("Simbolos? (s/n): ").lower() == "s"
            clave = generar_contrasena(largo, mayus, numeros, simbolos)
            fuerza = evaluar_fuerza(clave)
            print(f"\nTu contrasena es: {clave}")
            print(f"Fuerza: {fuerza}")
            guardar = input("Guardar? (s/n): ").lower() == "s"
            if guardar:
                with open("contrasenas.txt", "a") as archivo:
                    archivo.write(f"{clave} - {fuerza}\n")
                print("Guardada en contrasenas.txt")
        elif opcion == "2":
            print("\n--- HISTORIAL ---")
            try:
                with open("contrasenas.txt", "r") as archivo:
                    print(archivo.read())
            except FileNotFoundError:
                print("Todavia no hay contrasenas guardadas.")
        elif opcion == "3":
            print("Hasta luego!")
            break
        else:
            print("Opcion no valida")

if __name__ == "__main__":
    main()
