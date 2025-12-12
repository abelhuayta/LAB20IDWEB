estudiantes = []

def agregar():
    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    promedio = float(input("Promedio: "))
    estudiantes.append({"nombre": nombre, "edad": edad, "promedio": promedio})

def mostrar():
    for e in estudiantes:
        print(e)

def mejor():
    if not estudiantes:
        print("No hay estudiantes")
        return
    m = max(estudiantes, key=lambda x: x["promedio"])
    print(m)

def buscar():
    nom = input("Nombre a buscar: ")
    for e in estudiantes:
        if e["nombre"] == nom:
            print(e)
            return
    print("No encontrado")

def eliminar():
    nom = input("Nombre a eliminar: ")
    for e in estudiantes:
        if e["nombre"] == nom:
            estudiantes.remove(e)
            print("Eliminado")
            return
    print("No encontrado")

while True:
    print("\n1 agregar\n2 mostrar\n3 mejor promedio\n4 buscar\n5 eliminar\n6 salir")
    op = input("Opción: ")

    if op == "1":
        agregar()
    elif op == "2":
        mostrar()
    elif op == "3":
        mejor()
    elif op == "4":
        buscar()
    elif op == "5":
        eliminar()
    elif op == "6":
        break
    else:
        print("Opción inválida")
