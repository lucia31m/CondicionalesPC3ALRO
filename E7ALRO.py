# Ejercicio 7
# Condicionales en Python
# Lucia Ramos
anios_experiencia = int(input("Introduce tus años de experiencia en prograamcion: "))
tecnologia = input("¿Prefieres trabajar en (backend/frontend/fullstack)? ").lower()

if anios_experiencia >=5:
    senior = True
else:
    senior = False

if tecnologia == "backend" and senior:
    print("Proyecto asignado: microservicios para banca digital")
elif tecnologia == "frontend" and senior:
    print("Proyecto asignado: pLataforma de ventas en tiempo real")
elif tecnologia == "fullstack" and senior:
    print("Proyecto asignado: Ssitema ERP completo")
elif tecnologia == "backend" and not senior:
    print("Proyecto asignado: APIs basicas para e-commerce")
elif tecnologia == "frontend" and not senior:
    print("Proyecto asignado: Diseño de landing pages")
elif tecnologia == "fullstack" and not senior:
    print("Proyecto asignado: Modulo de autenticacion de usuarios")
else:
    print("Error: Tecnologia ingresada no reconocida")