""" Ingresa las notas de 3 exámenes y calcula el promedio. Si el promedio es mayor o igual a 11, muestra "Aprobado"; de lo contrario, muestra "Desaprobado". Si el promedio es 18 o más, muestra también "Excelente rendimiento"

n1 = int(input("Ingrese su nota 1: "))
n2 = int(input("Ingrese su nota 2: "))
n3 = int(input("Ingrese su nota 3: "))
p = (n1 + n2 + n3) / 3
if p >= 18:
    nom = ("Excelente rendimiento")
elif p >= 11:
    nom = ("Aprobado")
else:
    nom = ("Desaprobado")
print(f"TU promedio es: {p}, {nom}") """


#Ingresa las horas trabajadas y el pago por hora. Las primeras 40 horas se pagan normalmente y las horas adicionales se pagan al 50% más. Calcula y muestra el sueldo total.".#

ht = float(input("Ingrese sus horas de trabajo: "))
ph = float(input("Ingrese su pago x hora: "))
if ht <= 40:
    s = ht * ph 
else:
    he = ht - 40
    p_n = 40 * ph
    p_e = he * ph
    adi = p_e * 0.5
    s = p_n + p_e + adi
print(f"Sueldo total es: {s}")