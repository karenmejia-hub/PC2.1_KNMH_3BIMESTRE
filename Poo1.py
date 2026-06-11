# KNMH Clave: 9
import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo = pyfiglet.figlet_format("NOEMY")
print(Fore.GREEN + titulo + Style.RESET_ALL)
print("😹👻")

#Fundamentos de poo en python

# Se crea la clase carro
class Carro:

    # Se crea un constructor para la clase.
    #Se ejecuta automaticamente al crear un objeto
    def __init__(self, marca, modelo):

        #Se crean los atributos
        # y se guarda el valor recibido en el parametro marca.
        self.marca= marca

        #Se crea el atributo modelo y se guarda
        # el valor recibido en el parametro modelo.
        self.modelo = modelo

#Se crea un objeto llamado mi_carro
# la marca sera "Toyota" y el modelo Corolla
mi_carro = Carro("Totoya", "Corolla")
# Se imprime el atributo marca del objeto mi_carro
print("La marca es: " + mi_carro.marca)
print( "El modelo es: " + mi_carro.modelo)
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



