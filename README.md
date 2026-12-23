# programa-cumpra-python# Programa para calcular el valor de una compra

**Autor:** Alden Julian Garzon Polo  
**Descripción:** Programa desarrollado en Python que recorre una lista de productos, valida que sus precios y cantidades sean correctos, calcula el subtotal de cada uno mediante una función y muestra el valor total de la compra.

---

## Entradas, Proceso y Salidas

* **Entradas:** Una lista de diccionarios llamada `productos`, donde cada diccionario contiene tres claves: `nombre` (texto), `precio` (numérico) y `cantidad` (entero).
* **Proceso:** 
  1. Se inicializa un acumulador `total` en `0`.
  2. Se recorre la lista mediante un ciclo `for`.
  3. Se valida que el `precio` sea mayor o igual a `0` y que la `cantidad` sea un entero mayor que `0`. Si no cumple, se muestra `"Producto inválido"` y se omite con `continue`.
  4. Para los productos válidos, se invoca la función `calcular_subtotal(precio, cantidad)` y se suma el resultado al acumulador `total`.
* **Salidas:** Impresión en consola del nombre y subtotal de cada producto válido, seguido del valor total acumulado de toda la compra.

---

## Pseudocódigo

    INICIO
        DEFINIR FUNCIÓN calcular_subtotal(precio, cantidad)
            RETORNAR precio * cantidad
        FIN FUNCIÓN

        DEFINIR productos = [
            {"nombre": "Cuaderno", "precio": 5000, "cantidad": 2},
            {"nombre": "Lápiz", "precio": 2000, "cantidad": 3}
        ]

        DEFINIR total = 0

        PARA CADA producto EN productos HACER
            nombre = producto["nombre"]
            precio = producto["precio"]
            cantidad = producto["cantidad"]

            SI precio < 0 O cantidad <= 0 O cantidad NO ES ENTERO ENTONCES
                ESCRIBIR "Producto inválido"
                CONTINUAR
            FIN SI

            subtotal = calcular_subtotal(precio, cantidad)
            total = total + subtotal

            ESCRIBIR nombre, subtotal
        FIN PARA

        ESCRIBIR "Total de compra:", total
    FIN

---

## Prueba de escritorio

| Vuelta | Producto | Precio | Cantidad | ¿Es válido? | Subtotal | Total acumulado |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Inicio** | - | - | - | - | - | `0` |
| **1** | Cuaderno | `5000` | `2` | Sí (`5000 >= 0` y `2 > 0`) | `10000` | `10000` |
| **2** | Lápiz | `2000` | `3` | Sí (`2000 >= 0` y `3 > 0`) | `6000` | `16000` |

---

## Salida al ejecutar el programa

    Cuaderno 10000
    Lápiz 6000
    Total de compra: 16000

* **Salida que mostraría:**

      Cuaderno 10000
      Producto inválido
      Total de compra: 10000

* **Total final:** `10000`
* **Explicación:** Según las reglas del programa, un producto solo es válido si su cantidad es un número entero **mayor que 0** (`cantidad > 0`). Al tener `cantidad = 0`, el Lápiz no cumple la validación, por lo que entra en la condición `if`, imprime `"Producto inválido"` y ejecuta la instrucción `continue`. Esto hace que el ciclo salte el cálculo del subtotal y no sume nada al acumulador `total`, quedando únicamente el valor del Cuaderno (`10000`).
*
