import pyfiglet

'''Programa con menú interactivo para gestionar tareas'''

titulo = "Gestor de Tareas V1.0.0"
ascii_art = pyfiglet.figlet_format(titulo, font="slant") 
print(ascii_art)

tareas = []

def cargar_tareas():
    global tareas

    try:
        with open("ListasTareas.txt", "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
        tareas = contenido.split("//")
        print("\nLista de tareas cargada satisfactoriamente.")
    except FileNotFoundError:
        print("Archivo no encontrado. Por favor cree uno usando la opción 7.")
    finally:
        menu()

def mostrar_tareas():
    '''Muestra todas las tareas en la lista'''
    if not tareas:
        print("\nNo hay tareas registradas.\n")
        return
    print("\n--- Lista de tareas ---")
    for i, tarea in enumerate(tareas, start=1):
        print(f"{i}. {tarea}")
    print("-----------------------\n")

def agregar_tarea():
    '''Solicita al usuario una nueva tarea y la agrega'''

    tarea = input("Escribe la nueva tarea: ")
    tareas.append(tarea)
    print(f"Tarea '{tarea}' agregada con éxito.")

def tarea_completada():
    '''Clasifica una tarea como completada sin eliminarla'''
    try:
        tarea = int(input("¿Qué tarea desea definir como completada? (número): "))
        if tarea >0 and tarea<=len(tareas):
         tareas[tarea-1] = tareas[tarea-1] + " (Completada) ✅"
         print("¡Hecho!")
    except ValueError:
        print("El valor que ha digitado no es númerico. Vuelva a intentar.")
        
def eliminar_tarea():
    '''Permite al usuario eliminar una tarea por índice'''
    mostrar_tareas()
    if not tareas:
        return
    try:
        indice = int(input("Número de la tarea a eliminar: "))
        if 1 <= indice <= len(tareas):
            tarea_eliminada = tareas.pop(indice-1)
            print(f"Tarea '{tarea_eliminada}' eliminada.")
        else:
            print("Número inválido. Digíte una opción correcta.")
    except ValueError:
        print("El valor que ha digitado no es númerico. Vuelva a intentar.")

def editar_linea():
    '''Edita una línea de la lista de tareas'''

    try:
        tarea = int (input("¿Qué tarea desea editar?: "))
        if tarea >0 and tarea<=len(tareas):
            print("Tarea seleccionada: ", tareas[tarea-1])
            cambio = input("Edite aquí su tarea: ")
            tareas[tarea-1] = cambio
            if tareas[tarea-1] != "":
                print("Línea editada satisfactoriamente.")
            else:
                print("Línea vacía. Editela de nuevo con contenido.")
        else:
            print("Usted no ha digitado una opción correcta.")
    except ValueError:
        print("El valor que ha digitado no es númerico. Vuelva a intentar.")

def guardar_lista():
    '''Crear o sobrescribir un archivo txt'''

    texto = "//".join(tareas)
    with open("ListasTareas.txt", "w", encoding="utf-8") as archivo:
        archivo.write(texto)
    if texto.strip() != "":
        print("Archivo guardado satisfactoriamente.")
    else:
        print("Se ha guardado o generado el archivo sin contendo. Por favor agregue tareas.")

def menu():
    '''Menú principal'''
    while True:
        print("\n--- Menú de opciones ---")
        print("1. Cargar archivo de tareas")
        print("2. Mostrar tareas")
        print("3. Agregar tarea")
        print("4. Clasificar una tarea como completada")
        print("5. Eliminar tarea")
        print("6. Editar una línea")
        print("7. Guardar Lista de tareas")
        print("8. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1": cargar_tareas()
        elif opcion == "2": mostrar_tareas()
        elif opcion == "3": agregar_tarea()
        elif opcion == "4": tarea_completada()
        elif opcion == "5": eliminar_tarea()
        elif opcion == "6": editar_linea()
        elif opcion == "7": guardar_lista()
        elif opcion == "8":
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida, intenta de nuevo.")

if __name__ == "__main__":  #"Indíca" que el programa debe iniciar en menu().
    menu()                

