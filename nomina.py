# Sistema de nómina mensual - Programación I (ECOTEC)

#INGRESO DE DATOS
nombre = input("Nombre del empleado: ").strip()
cedula = input("Número de cedula (10 dígitos): ").strip()
cargo = input("Cargo: ").strip()

#VALIDACION DE CEDULA
#SE COMPRUEBA QUE LA PROVINCIA ESTE ENTRE 01 Y 24 O SEA 30 Y QUE EL TERCER DÍGITO SEA MENOR QUE 6.

if len(cedula) != 10 or not cedula.isdigit():
    print("Error: La Cedula Debe Tener 10 Digitos.")
    exit()

provincia = int(cedula[0:2])
tercer_digito = int(cedula[2])

if not ((1 <= provincia <= 24) or provincia == 30):
    print("Error: La Provincia Debe Estar En 01 & 24 O Ser 30.")
    exit()

if tercer_digito >= 6:
    print("Error: El Tercer Digito Debe Ser Menor Que 6.")
    exit()

#TOMA CADA UNO DE LOS 9 PRIMEROS DIGITOS DE LA CÉDULA (INDICES 0 A 8)
#SI EL RESULTADO SUPERA 9 SE RESTA 9 PARA MANTENERLO EN UN SOLO DIGITO

dig0 = int(cedula[0]) * 2
if dig0 > 9:
    dig0 = dig0 - 9

dig1 = int(cedula[1]) * 1
if dig1 > 9:
    dig1 = dig1 - 9

dig2 = int(cedula[2]) * 2
if dig2 > 9:
    dig2 = dig2 - 9

dig3 = int(cedula[3]) * 1
if dig3 > 9:
    dig3 = dig3 - 9

dig4 = int(cedula[4]) * 2
if dig4 > 9:
    dig4 = dig4 - 9

dig5 = int(cedula[5]) * 1
if dig5 > 9:
    dig5 = dig5 - 9

dig6 = int(cedula[6]) * 2
if dig6 > 9:
    dig6 = dig6 - 9

dig7 = int(cedula[7]) * 1
if dig7 > 9:
    dig7 = dig7 - 9

dig8 = int(cedula[8]) * 2
if dig8 > 9:
    dig8 = dig8 - 9
#SUMA LOS 9 RESULTADOS PARA CALCULAR LUEGO EL RESIDUO ENTRE 10

suma_digitos = dig0 + dig1 + dig2 + dig3 + dig4 + dig5 + dig6 + dig7 + dig8
residuo = suma_digitos % 10

if residuo == 0:
    verificador_digitos = 0
else:
    verificador_digitos = 10 - residuo

if verificador_digitos != int(cedula[9]):
    print("Error: La Cedula No Es Valida (Digito Incorrecto).")
    exit()

print("Cedula Valida.\n")

#INGRESO DE DATOS NUMERICOS
while True:
    try:
        sueldo_base = float(input("Sueldo base mensual (USD): "))
        if sueldo_base > 0:
            break
        print("El sueldo base debe ser mayor que 0.")
    except ValueError:
        print("Error: ingrese un número válido (use punto para decimales).")

while True:
    try:
        horas_extra = int(input("Horas extra trabajadas en el mes (0 a 60): "))
        if 0 <= horas_extra <= 60:
            break
        print("Las horas extra deben estar entre 0 y 60.")
    except ValueError:
        print("Error: ingrese un número entero para las horas extra.")

while True:
    try:
        bono = float(input("Bono adicional (USD, puede ser 0): "))
        if bono >= 0:
            break
        print("El bono no puede ser negativo.")
    except ValueError:
        print("Error: ingrese un número válido para el bono.")

#CALCULO NOMINA
valor_hora = sueldo_base / 240
pago_horas_extra = horas_extra * valor_hora * 1.5
total_ingresos1 = sueldo_base + pago_horas_extra + bono             # INGRESOS SIN FONDO DE RESERVA (BASE PARA FONDOS E IESS)

#FONDOS DE RESERVA (8.33 % SOBRE LOS INGRESOS ANTES DE DESCUENTOS)
respuesta = input("¿El empleado acumula Fondos de Reserva? (s/n): ").lower().strip()
if respuesta in ["s", "si", "sí"]:
    fondo_reserva = 0
else:
    fondo_reserva = total_ingresos1 * 0.0833

total_ingresos = sueldo_base + pago_horas_extra + bono + fondo_reserva    
while True:
    try:
        anticipos = float(input("Anticipos O Préstamos A Descontar (USD): "))
        if anticipos < 0:
            print("Los Anticipos No pueden Ser Negativos.")
        elif anticipos > total_ingresos:
            print(f"Los Anticipos No Deben Superar El Total De Ingresos (${total_ingresos:.2f}).")
        else:
            break
    except ValueError:
        print("Error: Ingrese Un Numero Valido De Los Anticipos.")

aporte_iess = total_ingresos1 * 0.0945                         # SE CAMBIA LA VARIABLE PORQUE EL IESS NO SE DESCUENTA DE LOS FONDOS
total_descuentos = aporte_iess + anticipos
sueldo_neto = total_ingresos - total_descuentos

if sueldo_neto < 500:
    rango = "*RANGO BAJO*"
elif sueldo_neto <= 1000:
    rango = "**RANGO MEDIO**"
else:
    rango = "***RANGO ALTO***"

#RECIBO DE PAGO
print("\n************************************************")
print("          ROL DE PAGOS")
print("************************************************")
print("EMPLEADO:", nombre)
print("CEDULA:", cedula)
print("CARGO:", cargo)
print("*************************************************")
print(f"SUELDO BASE:       $ {sueldo_base:.2f}")
print(f"HORAS EXTRA ({horas_extra}): $ {pago_horas_extra:.2f}")
print(f"BONO ADICIONAL:    $ {bono:.2f}")
print(f"FONDO RESERVA:    $ {fondo_reserva:.2f}")
print(f"TOTAL DE INGRESOS:    $ {total_ingresos:.2f}")
print("*************************************************")
print(f"APORTE AL IESS (9.45%): $ {aporte_iess:.2f}")
print(f"ANTICIPOS:         $ {anticipos:.2f}")
print(f"TOTAL DESCUENTOS:  $ {total_descuentos:.2f}")
print("************************************************")
print(f"SUELDO NETO:       $ {sueldo_neto:.2f}")
print(f"RANGO:             {rango}")
print("************************************************")