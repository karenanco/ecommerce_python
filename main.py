from.menu.menu import mostrar_menu_principal

def main():
    carrito = []
    while True:

        opcion = mostrar_menu_principal()

        if opcion == "ver menu":
            platos = ver_platos()

