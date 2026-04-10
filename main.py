import editar_tareas, ver_tareas,agregar_tareas,eliminar_tarea

tareas = []

while True:
    print("\n--- MENÚ DE TAREAS ---")
    print("1. Ver tareas")
    print("2. Agregar tarea")
    print("3. Editar tarea")
    print("4. Eliminar tarea")
    print("5. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        ver_tareas.vertareas(tareas)

    elif opcion == "2":
        agregar_tareas.agregartarea(tareas)

    elif opcion == "3":
       editar_tareas.editartarea(tareas)

    elif opcion == "4":
        eliminar_tarea.eliminartarea(tareas)

    elif opcion == "5":
        print("Saliendo del programa...")
        break

    else:
        print("Opción no válida.")