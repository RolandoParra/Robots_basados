from classes import robot
from classes import RobotAtaque
from classes import RobotDefesa
import time
import random
import os

bienvenido = r"""
 /$$$$$$$  /$$$$$$ /$$$$$$$$ /$$   /$$ /$$    /$$ /$$$$$$$$ /$$   /$$ /$$$$$$ /$$$$$$$   /$$$$$$ 
| $$__  $$|_  $$_/| $$_____/| $$$ | $$| $$   | $$| $$_____/| $$$ | $$|_  $$_/| $$__  $$ /$$__  $$
| $$  \ $$  | $$  | $$      | $$$$| $$| $$   | $$| $$      | $$$$| $$  | $$  | $$  \ $$| $$  \ $$
| $$$$$$$   | $$  | $$$$$   | $$ $$ $$|  $$ / $$/| $$$$$   | $$ $$ $$  | $$  | $$  | $$| $$  | $$
| $$__  $$  | $$  | $$__/   | $$  $$$$ \  $$ $$/ | $$__/   | $$  $$$$  | $$  | $$  | $$| $$  | $$
| $$  \ $$  | $$  | $$      | $$\  $$$  \  $$$/  | $$      | $$\  $$$  | $$  | $$  | $$| $$  | $$
| $$$$$$$/ /$$$$$$| $$$$$$$$| $$ \  $$   \  $/   | $$$$$$$$| $$ \  $$ /$$$$$$| $$$$$$$/|  $$$$$$/
|_______/ |______/|________/|__/  \__/    \_/    |________/|__/  \__/|______/|_______/  \______/ 
"""
mymy = r"""
                                                      ..........                                    
                                             ....:-------==:------::....                            
                                 .......:-------=+*#%%@@@@@@@@@@@%**---------:........              
                            ...:-------=+*#%%@@@@@@@@@@@@@%*+=---+*#%@@@@@%%#*+==------::...        
                 .....:--------=+*%%@@@@@%@@@@@@@@%*=---=+*%%@@@@@@@@@@@@@@%#+=--------=-........   
         ....:-----------=#%@@@@@@@@@@@@@@#*+=--=+*#%%@@@@@@@@@%%@@%#+=-------=-::.......:::::::::. 
    ...-===---------------------=+++----=+#%%@@@@@@@@@@@@@%%#+----------:........::::::::::::::::-:.
  ..:::::::::---==----------------------=++#%@@@@%%%*+=---------::........::::::::::::::::---------:
 .:=*#*+==---::-#@@@@@%*+=-----------------------------=-.........:::::::::::::::::-----------------
.:=++++++++****@@@@@@@@@@@@@%-----=-----------=--:........:::::::::::::::::::::---------------------
.-=+==+=====+%@@@@@@@@@@@@@*::::::::::----:.....::::::::::::::::::::::::----------------------------
:===========#@@@@@@@@@@@@@**##*+--::::::....:::::::::::::::::---------------------------------------
-==========+@@@@@@@@@@@@@+====+++**##*:...:::::::::::---------:------------------------------------:
-==========#@@@@@@@@@@@@#========++++:::::::::-----------------------------------------------------:
-==========#%%%%%%@@@@@@+====+=+++==-:::::-:-------------------------------------------------------:
-==========%@@%%%%%%%@@%====+=+====+:-------------------------------------------------------------::
-==========%@@@@@%@@@@@#=======+====-----------------------------------------------:---:--::::::::::
-==========%@@@@@@@@@@@#============-------------------------------------:----:::::::-::::::::::::::
-==========#@@@@@@@@@@@#===========-------------------------------------::::::::::::::::::::::::::::
-==========#@@@@@@@@@@@#==========+=-------------------------------:::::::::::::::::::::::::::::::::
-==========#@@@@@@@@@@@#============---------------------------:::::::::::::::::::::::::::::::::::::
-==========#@@@@@@@@@@@#============-------------------------:::::::::::::::::::::::::::::::::::::::
-==========#@@@@@@@@@@@#============---------------------:-:::::::::::::::::::::::::::::::::::::::::
-==========#@@@@@@@@@@@#============------------------::::::::::::::::::::::::::::::::::::::::::::::
-==========#@@@@@@@@@@@#============---------------:-:::::::::::::::::::::::::::::::::::::::::::::::
-==========#@@@@@@@@@@@#============--------------::::::::::::::::::::::::::::::::::::::::::::::::::
-==========#@@@@@@@@@@@#============-------------:::::::::::::::::::::::::::::::::::::::::::::::::::
-==========*@@@@@@@@@@@%============------------::::::::::::::::::::::::::::::::::::::::::::::::::::
:====+*+===*@@@@@@@@@@@%===========-------------:::::::::::::::::::::::::::::::::::::::::::::::::::.
:==+%%%#+==*@@@@@@@@@@@%===========------------::::::::::::::::::::::::::::::::::::::::::::::::::::.
:===%%%%#+=*@@@@@@@@@@@%===========------------::::::::::::::::::::::::::::::::::::::::::::::::::::.
:====+++*+=+@@@@@@@@@@@#===========------------::::::::::::::::::::::::::::::::::::::::::::::::::::.
:===-=++=====%@@@@@@@@@#===========-----------:::::::::::::::::::::::::::::::::::::::::::::::::::::.
:===%%%#*=---===+*%@@@@+===========-----------:::::::::::::::::::::::::::::::::::::::::::::::::::::.
:--=#%%%%*----===+======------=====-----------:::::::::::::::::::::::::::::::::::::::::::::::::::::.
:----==+*+---=+%@@@#*+==------=---------------:::::::::::::::::::::::::::::::::::::::::::::::::::::.
:---=+-==-=%%%@@@@@@@#*+==--------------------::::::::::::::::::::::::::::::::::::::::::::::::::-*#:
:---#%%%*=%%%%%%@@@@@%#*====------------------:::::::::::::::::::::::::::::--==::::::::::::-+%%%#*:.
:---+%%%%*%%%%%%%@@@@@#*====------------------::::::::::::::::::::::-#-++*-#+=-:::::::-*#%%%%####-. 
:-----=+++%%%%%%%@@@@@#+===-------------------::::::::::::::::::::::#-#+=::::::::=*%%%%%%%%@@@%%#:  
+%%*=-----=%%%%%%@@@@#+==---------------------::::::::::::::::::::::::::::::=#%%%%%%%%%@@#.:+#=..   
.*%%%%%%#+==#%%%%###===-----------------------::::::::::::::::::::::::-=*%%%%%%%%@@@@@%%#.          
 :%%%%%%%%%%%%#+========----------------------:::::::::::::::::::-+#%%%%%%%%+:..........            
 .%@@@@@@%@@@%%%@%%%*===------=====-----------:::::::::::::-=*%%%%%%%%*=..                          
 ...::.. . ..-*@@@@@@@@%%#=---=====-------------::::::=#%%%%%%%%%=:. .                              
                 ..+#@@@@@@@@%#+===-------------=*%%%%%%%%%*-.                                      
                      ..:*@@@@%%%@@%%#**###%%%@%%%%%%%+:..                                          
                            ..=#%%%%@@@@@@@@@%%%%#:.                                                
                                 -@@@@@@@@@@@@@@-                                                   
                                 .+@@@@@@@@@@@@#.                                                   
                                   ..:-=--:....                                                     
"""
money = 100
robots = []

def menu():
    os.system('clear')
    time.sleep(1)
    print(bienvenido)
    print()
    time.sleep(0.3)
    print(f"Saldo: ${money}")
    print()
    print()
    time.sleep(0.3)
    print("que deseas hacer?")
    time.sleep(0.3)
    print("1. Comprar tostadora")
    time.sleep(0.3)
    print("2. Vender tostadora")
    time.sleep(0.3)
    print("3. Ver tostadoras")
    time.sleep(0.3)
    print("4. Luchar")
    time.sleep(0.3)
    print("5. Salir")
    time.sleep(0.3)
    print()
    opcion = input("Ingrese el numero de la opcion: ")
    if opcion == "1":
        comprar_robot()
    elif opcion == "2":
        vender_robot()
    elif opcion == "3":
        ver_robots()
    elif opcion == "4":
        luchar()
    elif opcion == "5":
        print("Gracias por jugar!")
        time.sleep(2)
        exit()
    elif opcion.lower() == "gato calabaza":
        print(mymy)
        time.sleep(5)
        menu()
    else:
        print("Opcion no valida")
        time.sleep(1)
        menu()



def comprar_robot():
    global money
    os.system('clear')
    time.sleep(1)
    print("que tipo de tostadora quieres comprar?")
    time.sleep(0.3)
    print("1. Tostadora de ataque - $50")
    time.sleep(0.3)
    print("2. Tostadora de defensa - $75")
    time.sleep(0.3)
    print("3. Volver al menu")
    time.sleep(0.3)
    print()
    opcion = input("Ingrese el numero de la opcion: ")
    if opcion == "1":
        if money >= 5:
            money -= 50
            nombre = input("Ingrese el nombre de la tostadora: ")
            robot_ataque = RobotAtaque()
            robot_ataque.setName(nombre)
            robot_ataque.set_shield(0)
            robot_ataque.set_batery(random.randint(60, 100))
            robots.append(robot_ataque)
            print("tostadora de ataque comprado!")
    elif opcion == "2":
        if money >= 50:
            money -= 50
            nombre = input("Ingrese el nombre de la tostadora: ")
            robot_defesa = RobotDefesa()
            robot_defesa.setName(nombre)
            robot_defesa.set_shield(random.randint(40, 80))
            robot_defesa.set_batery(random.randint(80, 100))
            robots.append(robot_defesa)
            print("tostadora de defensa comprado!")
    elif opcion == "3":
        menu()
    else:
        print("Opcion no valida")
        time.sleep(1)
        comprar_robot()
    time.sleep(1)
    menu()

def vender_robot():
    global money
    os.system('clear')
    time.sleep(1)
    if len(robots) == 0:
        print("No tienes tostadoras para vender")
        time.sleep(2)
        menu()
    print("que tostadora quieres vender?")
    for i in range(len(robots)):
        print(f"{i+1}. {robots[i].get_name()} - ${25}")
    print(f"{len(robots)+1}. Volver al menu")
    opcion = input("Ingrese el numero de la opcion: ")
    if opcion == str(len(robots)+1):
        menu()
    elif opcion.isdigit() and int(opcion) > 0 and int(opcion) <= len(robots):
        money += 25
        del robots[int(opcion)-1]
        print("Tostadora vendida!")
    else:
        print("Opcion no valida")
        time.sleep(1)
        vender_robot()
    time.sleep(1)
    menu()

def ver_robots():
    os.system('clear')
    time.sleep(1)
    if len(robots) == 0:
        print("No tienes tostadoras")
        time.sleep(2)
        menu()
    print("tus tostadoras:")
    for i in range(len(robots)):
        print(f"{i+1}. {robots[i].get_name()} - Batery: {robots[i].get_batery()} - Shield: {robots[i].get_shield()}")
    print(f"{len(robots)+1}. Volver al menu")
    opcion = input("Ingrese el numero de la opcion: ")
    if opcion == str(len(robots)+1):
        menu()
    else:
        print("Opcion no valida")
        time.sleep(1)
        ver_robots()
    time.sleep(1)
    menu()

def luchar():
    os.system('clear')
    global money
    time.sleep(1)
    if len(robots) == 0:
        print("No tienes tostadoras para luchar")
        time.sleep(2)
        menu()
    print("elige tu tostadora para luchar:")
    for i in range(len(robots)):
        print(f"{i+1}. {robots[i].get_name()} - Batery: {robots[i].get_batery()} - Shield: {robots[i].get_shield()}")
    print(f"{len(robots)+1}. Volver al menu")
    opcion = input("Ingrese el numero de la opcion: ")
    if opcion == str(len(robots)+1):
        menu()
    elif opcion.isdigit() and int(opcion) > 0 and int(opcion) <= len(robots):
        robot_jugador = robots[int(opcion)-1]
        robot_enemigo = random.choice(robots)
        while robot_jugador.get_batery() > 0 and robot_enemigo.get_batery() > 0:
            ataque_jugador = random.randint(10, 30)
            ataque_enemigo = random.randint(10, 30)
            robot_enemigo.set_batery(robot_enemigo.get_batery() - ataque_jugador)
            robot_jugador.set_batery(robot_jugador.get_batery() - ataque_enemigo)
            print(f"Tu tostadora ataca con {ataque_jugador} de daño!")
            print(f"La tostadora enemiga ataca con {ataque_enemigo} de daño!")
            time.sleep(1)
        if robot_jugador.get_batery() > 0:
            print("¡Ganaste la batalla!")
            print("Recibiste $25 por ganar la batalla!")
            money += 25
        else:
            print("Perdiste la batalla my bro 😔...")
    else:
        print("Opcion no valida")
        time.sleep(1)
        luchar()
    time.sleep(1)
    input("(presione Enter para volver al menú)")
    menu()

menu()