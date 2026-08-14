# Reto - Manejo de Excepciones en Python

## Descripción

Este proyecto corresponde al reto de manejo de excepciones en Python. El objetivo es desarrollar una función que permita solicitar dos números al usuario, convertirlos a números enteros y realizar una división, controlando los posibles errores que puedan presentarse durante la ejecución del programa.

El programa implementa el manejo de excepciones mediante las estructuras `try`, `except` y `finally`, permitiendo controlar errores relacionados con la entrada de datos y la división entre cero.

## Objetivo

Crear un programa que maneje correctamente las excepciones al procesar datos proporcionados por el usuario.

La función desarrollada se llama `dividir_numeros()` y permite:

- Solicitar dos números mediante `input()`.
- Convertir los valores ingresados a números enteros.
- Realizar la división del primer número entre el segundo.
- Manejar excepciones específicas.
- Mostrar mensajes personalizados cuando ocurre un error.
- Mostrar un mensaje de finalización independientemente del resultado de la operación.
- Devolver el resultado de la división cuando la operación se realiza correctamente.

## Tecnologías utilizadas

- Python 3
- Visual Studio Code
- Git
- GitHub

## Manejo de excepciones

El programa utiliza las estructuras `try`, `except` y `finally` para controlar los posibles errores durante la ejecución.

### try

El bloque `try` contiene las instrucciones que pueden generar una excepción. En este caso, se utiliza para solicitar los datos al usuario, convertirlos a números enteros y realizar la división.

### except

Se utilizan excepciones específicas para controlar diferentes situaciones.

#### ValueError

Se produce cuando el usuario introduce un valor que no puede convertirse a un número entero.

El programa muestra el siguiente mensaje:

```text
Error: Debes introducir un número válido
```

#### ZeroDivisionError

Se produce cuando el usuario intenta realizar una división utilizando cero como divisor.

El programa muestra el siguiente mensaje:

```text
Error: No es posible dividir entre cero
```

### finally

El bloque `finally` se ejecuta independientemente de si la operación fue exitosa o si se produjo una excepción.

En este proyecto se utiliza para mostrar el siguiente mensaje:

```text
Operación finalizada
```

## Funcionamiento del programa

La función `dividir_numeros()` solicita al usuario dos números mediante `input()`. Posteriormente, convierte ambos valores a enteros y realiza la división del primer número entre el segundo.

Si los datos ingresados son correctos, se devuelve el resultado de la operación.

Si ocurre un error, el programa captura la excepción correspondiente y muestra un mensaje personalizado.

Finalmente, el bloque `finally` muestra el mensaje de finalización de la operación.

## Ejemplos de ejecución

### Ejecución correcta

Cuando el usuario introduce dos números válidos y el segundo número es diferente de cero:

```text
Introduce el primer número: 20
Introduce el segundo número: 5
Operación finalizada
Resultado de la división: 4.0
```

### Error por valor no válido

Cuando el usuario introduce un valor que no puede convertirse a entero:

```text
Introduce el primer número: hola
Introduce el segundo número: 5
Error: Debes introducir un número válido
Operación finalizada
```

### Error por división entre cero

Cuando el usuario introduce cero como segundo número:

```text
Introduce el primer número: 20
Introduce el segundo número: 0
Error: No es posible dividir entre cero
Operación finalizada
```

## Estructura del proyecto

```text
reto_excepciones/
│
├── reto.py
│
└── README.md
```

## Capturas de ejecución

![Captura del Reto](images/Evidencia_Reto_Funcionando.png)

### Ejecución correcta

Captura de la ejecución del programa realizando correctamente una división entre dos números válidos.

### Error de valor no válido

Captura de la ejecución del programa cuando se introduce un valor que no puede convertirse a entero, generando una excepción `ValueError`.

### Error de división entre cero

Captura de la ejecución del programa cuando se intenta dividir entre cero, generando una excepción `ZeroDivisionError`.

## Reflexión personal

El manejo de excepciones es importante porque permite desarrollar programas más robustos y preparados para situaciones inesperadas durante su ejecución. Un usuario puede introducir datos incorrectos o realizar operaciones que generen errores, por lo que es necesario controlar estas situaciones para evitar que el programa termine de manera inesperada.

En este reto fue posible aplicar las excepciones `ValueError` y `ZeroDivisionError` para controlar diferentes tipos de errores y mostrar mensajes claros al usuario. También se utilizó el bloque `finally`, que permite ejecutar una instrucción independientemente de si la operación fue exitosa o si ocurrió una excepción.

La realización de este ejercicio permitió comprender de manera práctica cómo utilizar `try`, `except` y `finally` para controlar errores en Python y mejorar la confiabilidad de los programas.

## Conclusión

El desarrollo de este reto permitió aplicar el manejo de excepciones en un programa funcional de consola. Se implementaron las excepciones `ValueError` y `ZeroDivisionError`, además del bloque `finally`, cumpliendo con los requerimientos establecidos para la actividad.

El programa permite procesar correctamente los datos ingresados por el usuario y responder de manera controlada ante situaciones de error, demostrando la importancia del manejo adecuado de excepciones en Python.
