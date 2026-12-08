# Preguntas del laboratorio

## Predicciones antes de ejecutar

- Ejercicio 1: Al depositar 500 en la primera cuenta, la función retornará True y su saldo pasará a 1500. Al intentar depositar -100 en la segunda cuenta, retornará False y su saldo permanecerá en 2000 sin afectar a la otra cuenta.
- Ejercicio 2: Al crear dos instancias de CuentaBancaria y modificar directamente cuenta_1.saldo, únicamente cambiará el saldo del primer objeto; el saldo de cuenta_2 conservará su valor inicial porque cada instancia ocupa su propio espacio en memoria.
- Ejercicio 3: depositar(100) devolverá True (saldo 600); retirar(200) devolverá True (saldo 400); retirar(600) devolverá False por fondos insuficientes, manteniendo el saldo final en 400.
- Ejercicio 4: Una persona con 17 años devolverá False en es_mayor_de_edad(). Tras ejecutar cumplir_anios(), su edad pasará a 18 y el método devolverá True. Si se crea con edad negativa, la validación ajustará su edad a 0.
- Ejercicio 5: Con cuatro objetos de edades [17, 20, 22, 19], se contarán 3 mayores de edad, se filtrarán 2 estudiantes de Sistemas, el promedio de edad será 19.50 y la persona de mayor edad será la de 22 años.

## ¿Cuál es la diferencia entre una clase y un objeto?

Una clase es la plantilla  que establece qué atributos y métodos tendrá un tipo de entidad , pero no almacena valores concretos por sí misma; mientras que un objeto es una realización concreta creada a partir de una clase. Cada objeto tiene identidad propia y mantiene su propio estado en memoria de forma independiente al resto de instancias.

## ¿Qué significa `self`?

self es una referencia a la instancia actual sobre la cual se está ejecutando el constructor o un método. Permite que cada objeto acceda y modifique sus propios atributos sin confundirlos con los datos de otros objetos creados a partir de la misma clase.

## Un error que detecté y cómo lo corregí

Error:* En retirar(monto) del Ejercicio 3, inicialmente validé únicamente if monto <= self.saldo:, lo que permitía "retirar" montos negativos y terminaba sumando dinero al saldo.
Corrección: Cambié la condición a if 0 < monto <= self.saldo: para exigir que el monto sea estrictamente mayor que cero además de no superar el saldo disponible.

## Dudas para el jueves

no