# 🔐 Mi Generador de Contraseñas Seguras

## ¿Quién lo hizo?
- Nombre: Milton
- Usuario de GitHub: rafaelito2018
- Fecha de entrega: 13 de diciembre de 2026

## ¿Para qué sirve mi proyecto?
Yo me di cuenta que mucha gente usa claves como "12345" o su cumpleaños, y eso es muy fácil de hackear.
Por eso hice este programa, para que cualquiera pueda crear una clave fuerte en segundos, sin complicarse.

## ¿Qué hace mi programa?
Cuando lo ejecutas, tú puedes:
1. Decirle qué tan larga quieres tu clave, de 4 a 32 caracteres.
2. Elegir si quieres que tenga mayúsculas, números y símbolos.
3. Si te equivocas y pones 2 o 50, el programa te avisa con un Error y te vuelve a pedir el número.
4. El programa te crea la clave al azar.
5. Te dice si tu clave es Débil, Media o Fuerte.
6. Te la guarda en un archivo que se llama contrasenas.txt para que no la pierdas.
7. Y con el menú puedes generar otra o salir cuando quieras.

## ¿Qué aprendí en cada unidad?
- Unidad 1: A usar variables y pedir datos al usuario.
- Unidad 2: A usar if y while para validar la longitud.
- Unidad 3: A usar funciones y a guardar en archivos.
- Unidad 4: A usar programación funcional, como lambda y comprensión de listas, para que el código quede más corto.

## ¿Cómo se usa?
1. Abres el archivo generador.py
2. Eliges la opción 1
3. Respondes (S) o (N) a las preguntas
4. Pones la longitud, por ejemplo 12
5. Listo, copias tu clave nueva.

   ## Estructura de Programación Usada

Mi programa está dividido en 6 partes:

### 1. Variables (Unidad 1)
Guardo las letras, números y símbolos que se van a usar para crear la contraseña.

### 2. Menú con while (Unidad 2)
El programa muestra un menú y no se cierra hasta que el usuario elige Salir.

### 3. Validación con if / else (Unidad 2)
Si la longitud es menor a 4 o mayor a 32, muestra Error y vuelve a pedir el número.

### 4. Funciones (Unidad 3)
- generar_contrasena(): Crea la contraseña al azar.
- guardar_contrasena(): Guarda la contraseña en el archivo.
- evaluar_fuerza(): Dice si es Débil, Media o Fuerte.

### 5. Guardar en Archivo (Unidad 3)
La contraseña se guarda en el archivo contrasenas.txt para no perderla.

### 6. Programación Funcional (Unidad 4)
Uso comprensión de listas y lambda para que el código quede más corto:
contrasena = "".join([random.choice(caracteres) for _ in range(longitud)])
evaluar = lambda clave: "Fuerte" if len(clave) >= 12 else "Débil"
