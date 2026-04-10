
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