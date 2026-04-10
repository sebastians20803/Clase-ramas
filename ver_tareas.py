def vertareas(tareas):
    
    if len(tareas) == 0:
            print("No hay tareas.")
    else:
        print("\nLista de tareas:")
        for i in range(len(tareas)):
            print(str(i + 1) + ". " + tareas[i])