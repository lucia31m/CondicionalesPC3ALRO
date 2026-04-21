# Ejercicio 1
# Condicionales en Python
# Lucia Ramos

temperatura = float(input("Ingrece la temperatura actual en grados Celsius: "))

if temperatura > 35:
    print("Alerta: Calor extremo")
elif temperatura >= 26 and temperatura<=35:
    print("Hace Calor")
elif temperatura >=16 and temperatura <=25:
    print("Clima agradable")
elif temperatura >= 6 and temperatura <= 15:
    print("Hace Frio")
elif temperatura <= 5:
    print("Alerta:Frio extremo")
else:
    print("Valor no valido, intente de nuevo")
