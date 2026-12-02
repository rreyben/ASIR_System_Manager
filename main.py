#Importar funciones de los otros ficheros
import menu1
import menu2
import menu3

#FUnciones
def mostrar_menu_principal(): # Funcion que muestra el menu principal
    opcion = 0
    while opcion != 4: # Hasta que no se pulse la opción 4 no sesale del bucle
        menu1.clear() # funcion que cogemos de dichero menu1 que borra la pantalla
        print("****** Menu Principal ******")
        print("1. Informacion del sistema")
        print("2. Gestion de archivos y copias")
        print("3. Monitorizacion del equipo")
        print("4. Salir")

        opcion = int(input("Seleccione una opcion: ")) # Pedimos una opcion

        match opcion:
            case 1:
                menu1.mostrar_menu() # Mostramos el submenu 1
            case 2:
                menu2.mostrar_menu() # Mostramos el submenu 2
            case 3:
                menu3.mostrar_menu() # Mostramos el submenu 3
            case 4:
                menu1.clear()
                print("Saliendo. Gracias por utilizar mi Menu :)")
            case _:
                menu1.clear()
                print("Opcion no valida, introduzca una opcion entre [1-4].")
                menu1.pausa() # Función que nos dice que para continuar tenemos que pulsar una tecla

#Programa Principal
mostrar_menu_principal() # Mostramos la función que muestra el menu principal
