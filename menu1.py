#Importar modulo
import os

#Funciones
def pausa(): # Funcio que para el script hasta que pulsemos una tecla
    tecla = input("Pulse una tecla para continuar...")

def clear(): # Limpiamos la pantalla
    os.system("clear")

def info_sistema(): # Recogemos los datos en varibles y la mostramos
    nom_equipo = os.uname().nodename
    so = os.uname().sysname
    cpu = os.cpu_count()

    print(f"Nombre del equipo: {nom_equipo}")
    print(f"SO: {so}")
    print(f"Numero de CPUs: {cpu}")

def directorio_actual(): # Cogemos el directorio actual y lo mostramos
    dir = os.getcwd()
    print(f"Directorio actual: {dir}")

def listar_carpeta(): # listamos el contenido de la carpeta y lo mostramos
    listar = os.listdir("./laboratorio")
    print("Contenido de laboratorio:")
    print(f"{listar}")

def crear_carpeta():
    try: # Intentamos crear la carpeta
        os.makedirs("./laboratorio/salidas/prueba_os")
    except: # Si ya esta creada controlamos el error y pondra este mensaje
        print("Error: Carpeta ya existente")
    else: # Sino esta creada pone que se hizo exitosamente
        print("Carpeta [prueba_os] creada en [./laboratorio/salidas]")

def mostrar_menu(): # Funcion para mostrar el submenu
    opcion = 0
    while opcion != 5: # Bucle hasta que no se escoja una opción diferente no se sale
        clear()
        print("****** Menu 1 - Informacion del sistema ******")
        print("1. Ver nombre del equipo, SO y numero de CPUs")
        print("2. Ver directorio actual")
        print("3. Listar carpeta laboratorio")
        print("4. Crear carpeta de prueba")
        print("5. Volver al menu principal")

        opcion = int(input("Seleccione una opcion: ")) # Se elije una opción

        match opcion:
            # Dependiendo de la opción que se elija llamamos a una función o otra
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
            case _: # Si no elije entre la opción 1 y 5 sale esto
                clear()
                print("Opcion no valida, introduzca una opcion entre [1-5].")
                pausa()
