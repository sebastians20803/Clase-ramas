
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
