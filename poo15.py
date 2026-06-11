# KNMH Clave: 9
import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo = pyfiglet.figlet_format("NOEMY")
print(Fore.GREEN + titulo + Style.RESET_ALL)
print("😹👻")
# Prof. Christian
# Fundamentos de POO en Python

# Se crea una clase llamada CuentaBancaria
class CuentaBancaria:

    # Constructor de la clase
    def __init__(self, saldo):

        # Atributo privado
        # El usuario no debe modificarlo directamente
        self.__saldo = saldo

    # Método público para depositar dinero
    def depositar(self, cantidad):

        # Proceso interno oculto al usuario
        self.__saldo += cantidad

        print("Depósito realizado correctamente")

    # Método público para consultar saldo
    def consultar_saldo(self):

        # Devuelve el saldo actual
        return self.__saldo


# Crear objeto
cuenta = CuentaBancaria(1000)

# Depositar dinero
cuenta.depositar(500)

# Consultar saldo
print("Saldo actual:", cuenta.consultar_saldo())
print('''

⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢇⠀⠃⣈⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣤⣤⣤⣄⣀⡀⠙⠞⠁⠀⠀⠀⣀⣀⣀⣀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢰⡏⢻⣫⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢿⠟⣿⠀⠀⠀⠀⠀
⠀⠀⠀⠀⡐⡄⣸⣰⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣄⣿⠀⠀⠀⠀⠀
⠀⠀⣀⠠⢝⡜⣿⣿⡟⢉⣭⡝⢿⣿⣿⣿⡟⣭⣭⠉⢻⣿⡿⡠⠒⠀⠀⠀
⡴⣟⣿⣻⣆⢰⣿⣿⠀⢸⣿⣿⢸⣿⣿⣿⠙⣿⣿⠇⠈⣿⣿⠱⠭⠄⠀⠀
⢷⣿⡀⣸⣿⡞⣿⣿⣄⠀⠉⠁⣼⣿⢿⣿⣧⠈⠁⠀⣰⣿⣿⣠⣴⣶⣦⣄
⠈⠉⠉⠉⠉⠉⠉⠉⠉⠉⠉⠉⠙⠒⠓⠒⠛⠛⠛⠛⠛⠛⠓⠻⡏⣿⣿⠿ 

''')