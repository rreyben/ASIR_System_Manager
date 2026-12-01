#Importar funciones
import menu1
import menu2
import menu3

#FUnciones
def pausa():
    tecla = input("Pulse una tecla para continuar...")

def mostrar_menu_principal():
    opcion = 0
    while opcion != 4:
        menu1.clear()
        print("****** Menu Principal ******")
        print("1. Informacion del sistema")
        print("2. Gestion de archivos y copias")
        print("3. Monitorizacion del equipo")
        print("4. Salir")

        opcion = int(input("Seleccione una opcion: "))

        match opcion:
            case 1:
                menu1.mostrar_menu()
            case 2:
                menu2.mostrar_menu()
            case 3:
                menu3.mostrar_menu()
            case 4:
                menu1.clear()
                print("Saliendo. Gracias por utilizar mi Menu :)")
            case _:
                menu1.clear()
                print("Opcion no valida, introduzca una opcion entre [1-4].")
                pausa()

#Programa Principal
mostrar_menu_principal()
