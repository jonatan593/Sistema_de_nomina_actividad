# Sistema de Nómina Mensual en Python

Proyecto de consola desarrollado en Python para la asignatura de Programación I en la Universidad ECOTEC. Simula el cálculo de un rol de pagos mensual aplicando validaciones de entrada, manejo de errores y cálculos de ingresos y descuentos con formato a dos decimales.

## Funcionamiento del programa
El sistema solicita los datos básicos del trabajador y los valores correspondientes al mes por consola, valida que la información ingresada sea correcta y muestra un resumen final con el detalle de ingresos, descuentos, sueldo neto y clasificación salarial.

## Validaciones y cálculos
- **Cédula ecuatoriana:** comprueba que tenga 10 dígitos numéricos, que los dos primeros correspondan a una provincia válida (`01` a `24` o `30`), que el tercer dígito sea menor que `6` y aplica el algoritmo de módulo 10 con coeficientes `2` y `1` (restando `9` cuando un producto supera `9`) para verificar el décimo dígito.
- **Manejo de errores y rangos:** utiliza `try` / `except ValueError` y bucles de validación para evitar cierres por entradas no numéricas y controlar los rangos de cada campo.
- **Valor hora y horas extra:** calcula el valor por hora dividiendo el sueldo base para `240`, y el pago de horas extra (`0` a `60` horas) multiplicando por el valor hora y el recargo de `1.5`.
- **Ingresos, IESS y anticipos:** suma sueldo base, horas extra y bonificación para obtener el total de ingresos; calcula el aporte personal al IESS (`9.45%`) y descuenta los anticipos registrados (sin superar el total de ingresos).
- **Sueldo neto y clasificación:** calcula el sueldo neto restando aporte al IESS y anticipos del total de ingresos, clasifica el resultado en rango bajo (`< $500.00`), rango medio (`$500.00` a `$1000.00`) o rango alto (`> $1000.00`), y muestra los montos con `:.2f`.

## Ejemplo de ejecución

```text
=== SISTEMA DE NÓMINA MENSUAL ===
Nombres y apellidos: Jonathan Castillo
Cédula: 1104567890
Sueldo base mensual (USD): 600
Horas extra (0 - 60): 10
Bonificación adicional (USD): 50
Anticipos o préstamos (USD): 40

--- RESUMEN DE NÓMINA ---
Empleado: Jonathan Castillo
Cédula: 1104567890
Total ingresos: $687.50
Aporte IESS (9.45%): $64.97
Anticipos: $40.00
Sueldo neto: $582.53
Clasificación salarial: Rango medio
## Authors

- [@jonatan593](https://github.com/jonatan593)




## Installation

Install my-project with npm

```bash
  npm install my-project
  cd my-project
```
    
## Optimizations

What optimizations did you make in your code? E.g. refactors, performance improvements, accessibility


## Roadmap

- Additional browser support

- Add more integrations


## Tech Stack

**Client:** React, Redux, TailwindCSS

**Server:** Node, Express

