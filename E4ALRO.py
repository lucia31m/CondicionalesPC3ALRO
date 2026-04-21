# Ejercicio 4
# Condicionales en Python
# Lucia Ramos

estatura = float(input("Ingrece su estatura en metros: "))

if estatura >= 1.30:
    print("Puedes subir a la montaña rusa")
elif estatura >=1.20 and estatura <= 1.29:
    print("Puede subir con un acompañante")
else:
    print("No puedes subir a la montala rusa")
