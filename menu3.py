#Importar modulos
import subprocess
from os import system

#Funciones
def pausa(): # Función que para el script hasta que pulsemos una tecla
    tecla = input("Pulse una tecla para continuar...")

def ver_interfaz():
    subprocess.run(["ip", "a"]) # Ejecutamos el comado y se muestra el resultado

def memoria_ram():
    subprocess.run(["free", "-h"]) # Ejecutamos el comado y se muestra el resultado

def archivos_montados():
    subprocess.run(["df", "-h"]) # Ejecutamos el comado y se muestra el resultado

def ping_ip():
    try: # Intentamos hacer ping a la ip del servidor
        ping = subprocess.run(["ping", "-c 3", "192.168.50.10"], text=True, timeout=5)
    except: # Si no hay conexión pondremos fallida
        print("Conexion fallida")
    else: # Si hay conexión mostrara el resultado del ping y pondra conexión correcta
        print("Conexion establecida")


def mostrar_menu(): # Funcion para mostrar el submenu
    opcion = 0
    while opcion != 5: # Bucle hasta que no se escoja una opción diferente no se sale
        system("clear")
        print("***** Menu 3 - Monitorización del equipo *****")
        print("1. Interfaces de red y IPs")
        print("2. Memoria RAM disponible")
        print("3. Espacio de archivos montados")
        print("4. Conectividad con el servidor")
        print("5. Volver al menu principal")

        opcion = int(input("Seleccione una opcion: ")) # Se elije una opción

        match opcion:
            # Dependiendo de la opción que se elija llamamos a una función o otra
            case 1:
                system("clear")
                ver_interfaz()
                pausa()
            case 2:
                system("clear")
                memoria_ram()
                pausa()
            case 3:
                system("clear")
                archivos_montados()
                pausa()
            case 4:
                system("clear")
                ping_ip()
                pausa()
            case 5:
                system("clear")
                print("Volviendo al menu principal...")
                pausa()
            case _: # Si no elije entre la opción 1 y 5 sale esto
                system("clear")
                print("Opcion no valida, introduzca una opcion entre [1-5].")
                pausa()
