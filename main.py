

tareas = []
def vertareas(tareas):
    if len(tareas) == 0:
            print("No hay tareas.")
    else:
        print("\nLista de tareas:")
        for i in range(len(tareas)):
            print(str(i + 1) + ". " + tareas[i])

def agregartarea(tareas):
    nueva = input("Escribe la nueva tarea: ")
    tareas.append(nueva)
    print("Tarea agregada.")

def editartarea(tareas):
    if len(tareas) == 0:
            print("No hay tareas para editar.")
    else:
        for i in range(len(tareas)):
            print(str(i + 1) + ". " + tareas[i])
        num = int(input("Número de tarea a editar: "))
        if num >= 1 and num <= len(tareas):
            tareas[num - 1] = input("Nueva descripción: ")
            print("Tarea actualizada.")
        else:
            print("Número inválido.")

def eliminartarea(tareas):
    if len(tareas) == 0:
            print("No hay tareas para eliminar.")
    else:
        for i in range(len(tareas)):
            print(str(i + 1) + ". " + tareas[i])
        num = int(input("Número de tarea a eliminar: "))
        if num >= 1 and num <= len(tareas):
            tareas.pop(num - 1)
            print("Tarea eliminada.")
        else:
            print("Número inválido.")







while True:
    print("\n--- MENÚ DE TAREAS ---")
    print("1. Ver tareas")
    print("2. Agregar tarea")
    print("3. Editar tarea")
    print("4. Eliminar tarea")
    print("5. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        vertareas(tareas)

    elif opcion == "2":
        agregartarea(tareas)

    elif opcion == "3":
       editartarea(tareas)

    elif opcion == "4":
        eliminartarea(tareas)

    elif opcion == "5":
        print("Saliendo del programa...")
        break

    else:
        print("Opción no válida.")