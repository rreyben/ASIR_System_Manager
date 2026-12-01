#Importar modulo
import os

#Funciones
def pausa():
    tecla = input("Pulse una tecla para continuar...")

def clear():
    os.system("clear")

def info_sistema():
    nom_equipo = os.uname().nodename
    so = os.uname().sysname
    cpu = os.cpu_count()

    print(f"Nombre del equipo: {nom_equipo}")
    print(f"SO: {so}")
    print(f"Numero de CPUs: {cpu}")

def directorio_actual():
    dir = os.getcwd()
    print(f"Directorio actual: {dir}")

def listar_carpeta():
    listar = os.listdir("./laboratorio")
    print("Contenido de laboratorio:")
    print(f"{listar}")

def crear_carpeta():
    try:
        os.makedirs("./laboratorio/salidas/prueba_os")
    except:
        print("Error: Carpeta ya existente")
    else:
        print("Carpeta [prueba_os] creada en [./laboratorio/salidas]")

def mostrar_menu():
    opcion = 0
    while opcion != 5:
        clear()
        print("****** Menu 1 - Informacion del sistema ******")
        print("1. Ver nombre del equipo, SO y numero de CPUs")
        print("2. Ver directorio actual")
        print("3. Listar carpeta laboratorio")
        print("4. Crear carpeta de prueba")
        print("5. Volver al menu principal")

        opcion = int(input("Seleccione una opcion: "))

        match opcion:
            case 1:
                clear()
                info_sistema()
                pausa()
            case 2:
                clear()
                directorio_actual()
                pausa()
            case 3:
                clear()
                listar_carpeta()
                pausa()
            case 4:
                clear()
                crear_carpeta()
                pausa()
            case 5:
                clear()
                print("Volviendo al menu principal...")
                pausa()
            case _:
                clear()
                print("Opcion no valida, introduzca una opcion entre [1-5].")
                pausa()
