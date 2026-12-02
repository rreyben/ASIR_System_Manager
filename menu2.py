#Importar modulos
import os
import shutil
from os import system

#Funciones
def pausa():
    tecla = input("Pulse una tecla para continuar...")

def copiar_fichero1():
    try: # Intentamos crear el directorio ya que no dependemos de que este creado
       os.makedirs("./laboratorio/salidas")
    except: # Si esta creado controlamos el error y ponemos que ya esta creado
       print("Directorio [./laboratorio/salidas] ya estaba creado.")
    else: # Si no da error ponemos que no estaba creado
       print("Directorio [./laboratorio/salidas] no estaba creado.")
    finally: # Y si hay o no hay fallo copia el archivo
       origen = "./laboratorio/ejemplo.txt"
       destino = "./laboratorio/salidas/ejemplo_1copia.txt"
       shutil.copy(origen, destino)
       print("Fichero copiado en [./laboratorio/salidas/ejemplo_1copia.txt]")

def copiar_fichero2():
    try: # Intentamos crear el directorio ya que no dependemos de que este creado
       os.makedirs("./laboratorio/salidas")
    except: # Si esta creado controlamos el error y ponemos que ya esta creado
       print("Directorio [./laboratorio/salidas] ya estaba creado")
    else: # Si no da error ponemos que ha sido creada
       print("Directorio [./laboratorio/salidas] creada con exito")
    finally: # Y si hay o no hay fallo copia el archivo
       origen = "./laboratorio/ejemplo.txt"
       destino = "./laboratorio/salidas/ejemplo_2copia.txt"
       shutil.copy2(origen, destino)
       print("Fichero copiado en [./laboratorio/salidas/ejemplo_2copia.txt]")

def capacidad_gib():
    capacidad = shutil.disk_usage("./laboratorio")
    # Consultamos el uso y pasamos los bits a GIB dividiendo entre 2^33
    print("Capacidad de [./laboratorio]")
    # Ponemos :.2f para que solo haya 2 decimales
    print(f"Total: {capacidad.total / 2 ** 33 :.2f} GIB")
    print(f"Usado: {capacidad.used / 2 ** 33 :.2f} GIB")
    print(f"Libre: {capacidad.free / 2 ** 33 :.2f} GIB")

def comprimir_zip():
    carpeta = "./laboratorio/salidas/carpeta_comprimir"
    try: # Intentamos crear el directorio ya que no dependemos de que este creado
       os.makedirs(carpeta)
    except: # Si esta creado controlamos el error y ponemos que ya esta creado
       print("Carpeta [./laboratorio/salidas/carpeta_comprimir] ya creada")
    else: # Si no da error ponemos que ha sido creada
       print("Carpeta [./laboratorio/salidas/carpeta_comprimir] creada con exito")
    finally: # Estubuesen creados o no comprimimos el archivo
       comprimido = "./laboratorio/salidas/carpeta_comprimir.zip"
       shutil.make_archive(carpeta, "zip") # Le ponemos la extension zip
       print("Archivo ZIP creado en [./laboratorio/salidas/carpeta_comprimir.zip]")

def mostrar_menu():
    opcion = 0
    while opcion != 5: # Bucle hasta que no se elija la opcion 5 no para
        system("clear")
        print("***** Menu 2 - Archivos y copias *****")
        print("1. Copiar ejemplo.txt a salidas")
        print("2. Copiar ejemplo.txt conservando metadatos")
        print("3. Espacio en GiB de laboratorio")
        print("4. Crear archivo ZIP en salidas")
        print("5. Volver al menu principal")

        opcion = int(input("Seleccione una opcion: ")) # Pedimos opción

        match opcion:
            # Las distintas opciones del menu que llaman a las funciones de arriba
            case 1:
                system("clear")
                copiar_fichero1()
                pausa()
            case 2:
                system("clear")
                copiar_fichero2()
                pausa()
            case 3:
                system("clear")
                capacidad_gib()
                pausa()
            case 4:
                system("clear")
                comprimir_zip()
                pausa()
            case 5:
                system("clear")
                print("Volviendo al menu principal...")
                pausa()
            case _: # Si no elije entre la una opcion entre 1 y 5 sale esto 
                system("clear")
                print("Opcion no valida, introduzca una opcion entre [1-5].")
                pausa()
