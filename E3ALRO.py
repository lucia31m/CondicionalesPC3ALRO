# Ejercicio 3
# Condicionales en Python
# Lucia Ramos

compra = float(input("Ingrece el total de su compra en quetzales: "))

if compra > 500:
    descuento = compra * 0.20
elif compra >= 300 and compra <= 500:
    decuento = compra * 0.15
elif compra >=100 and compra <=299:
    descuento = compra * 0.10
else:
    descuento = 0

totalPagar= compra-descuento

print("Total antes del descuento: Q", compra)
print("Descuento aplicado: Q", descuento)
print("Total a pagar: Q", totalPagar)