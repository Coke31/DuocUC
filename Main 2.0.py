def register_mascota():
    n_mascota = input("¿Cual es el nombre de tu mascota?")
    raza = input("¿Cual es la raza de tu mascota?")
    edad = int(input("¿Cual es la edad de tu mascota?"))
    encontrada = False
    for cmascota in mascotas:
        if n_mascota == cmascota['nombre']:
            encontrada = True
            print("Mascota ya ingresada")
            break
    if not encontrada:
        mascota = {
            "nombre": n_mascota,
            "raza": raza,
            "edad": edad,
            "vacuna": []
        }
        mascotas.append(mascota)
        print("Mascota registrada correctamente")


def register_vacuna():
    buscador = input("Cual es la nombre de tu mascota")
    encontrada = False
    for mascota in mascotas:
        if buscador == mascota['nombre']:
            nombre_vacuna = input("Cual es el nombre de la vacuna")
            mascota['vacuna'].append(nombre_vacuna)
            print("Se agrego la vacuna a tu informe")
            encontrada = True
            break
    if not encontrada:
        print("No se encontro la mascota")


def search_all_mascotas():
    if len(mascotas) == 0:
        print("No hay mascotas registradas")
    else:
        print("\n Mascotas registradas:")
        for mascota in mascotas:
            print(f"Nombre:{mascota['nombre']}")
            print(f"Raza:{mascota['raza']}")
            print(f"edad:{mascota['edad']}")
            print("Vacunas:")
            if len(mascota["vacuna"]) == 0:
                print(f"No hay vacuna registrada")
            else:
                for vacuna in mascota["vacuna"]:
                    print(f"-{vacuna}")
            print()


def search_mascota():
    buscador = input("¿Cual es el nombre?")
    encontrada = False
    for mascota in mascotas:
        if buscador == mascota['nombre']:
            print(f"Nombre:{mascota['nombre']}")
            print(f"Raza:{mascota['raza']}")
            print(f"Edad:{mascota['edad']}")
            print("Vacunas:")
            if len(mascota["vacuna"]) == 0:
                print("No hay vacunas registrada")
            else:
                for vacuna in mascota["vacuna"]:
                    print(f"-{vacuna}")
            encontrada = True
            break
    if not encontrada:
        print("Mascota no encontrada")


def remove_mascota():
    eliminar = input("Nombre de la mascota:")
    encontrada = False
    for mascota in mascotas:
        if eliminar == mascota['nombre']:
            mascotas.remove(mascota)
            print("Datos eliminados correctamente")
            encontrada = True
            break
    if not encontrada:
        print("Nombre no encontrado")


def update_mascota():
    nombre = input("¿Cual es el nombre de la mascota que andas buscando?")
    encontrada = False
    for mascota in mascotas:
        if nombre == mascota['nombre']:
            actualizar_nombre = input(
                "¿Quieres actualizar el nombre?\n").lower()
            actualizar = False
            if actualizar_nombre == "si":
                nombre_actu = input(
                    "¿Cual es el nuevo nombre que quieres colocarle?")
                encontrado = False
                for acmascota in mascotas:
                    if nombre_actu == acmascota["nombre"] and acmascota != mascota:
                        print("Ese nombre ya esta registrado")
                        encontrado = True
                        break
                if not encontrado:
                    mascota['nombre'] = nombre_actu
                    actualizar = True
            actualizar_raza = input("¿Quieres actualizar la raza?").lower()
            if actualizar_raza == "si":
                raza = input("¿Cual es la raza de tu mascota?")
                mascota['raza'] = raza
                actualizar = True
            actualizar_edad = input("¿Quieres actualizar la edad?").lower()
            if actualizar_edad == "si":
                edad = int(input("¿Cual es la edad de tu mascota?"))
                mascota['edad'] = edad
                actualizar = True
            if actualizar:
                print("Datos de la mascota actualizada")
            else:
                print("No se realizan cambios")
            encontrada = True
            break
    if not encontrada:
        print("Nombre no encontrado")


def cerrar_programa():
    print("Hasta luego")


mascotas = []


while True:
    print("====MENU DE OPCION====")
    try:
        opcion = int(input(" 1.Registrar Mascota \n "
                           "2.Registrar Vacuna \n"
                           " 3.Mostrar las mascotas registradas \n"
                           " 4.Buscar mascota \n"
                           " 5.Eliminar mascota \n"
                           " 6.Actualizar datos de tu mascota \n"
                           " 7. Salir \n"
                           "Opcion a eleguir: "))
        if opcion == 1:
            register_mascota()
        elif opcion == 2:
            register_vacuna()
        elif opcion == 3:
            search_all_mascotas()
        elif opcion == 4:
            search_mascota()
        elif opcion == 5:
            remove_mascota()
        elif opcion == 6:
            update_mascota()
        elif opcion == 7:
            cerrar_programa()
            break
        else:
            print("Error escribir una opcion correcta")
    except ValueError:
        print("Error opcion incorrecta")
