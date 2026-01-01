import time
import os
import random
import webbrowser
import pywhatkit
from colorama import init, Fore
import sys

init(autoreset=True)

HEADER = "WELCOME TO THE REALM OF VECToR!\n"

os.system("cls")
print(Fore.LIGHTBLACK_EX + "Booting into VECToR Core...")
time.sleep(2)
print(Fore.LIGHTBLACK_EX + "Starting the System...")
time.sleep(2)
print(Fore.LIGHTBLACK_EX + "System Ready.")
time.sleep(3)
os.system("cls")

print(Fore.RED + "===================================")
print(Fore.RED + "        V E C T o R   C O R E")
print(Fore.RED + "              2 . 0")
print(Fore.RED + "===================================")

time.sleep(2)

while True:
    print("Welcome! Let's set up your VECToR account.")
    time.sleep(2)

    username = input("ENTER YOUR USERNAME : ")
    password = input("ENTER YOUR PASSWORD : ")
    password2 = input("ENTER THE PASSWORD AGAIN : ")

    if password2 != password:
        print(Fore.LIGHTRED_EX + "ERROR : ENTER THE SAME PASSWORD")
        time.sleep(2)
        os.system("cls")
        continue
    else:
        print("Checking The ACCOUNT Details...")
        time.sleep(2)
        print("You have been Successfully Signed In!")
        time.sleep(2)
        os.system("cls")
        break  

while True:
    for char in HEADER:
        print(Fore.LIGHTMAGENTA_EX + char, end="", flush=True)
        time.sleep(0.05)

    print()
    time.sleep(1)
    print(Fore.BLUE + "Type 'help' to see all commands")
    time.sleep(1)

    command_checker = input(
        "CHOOSE ONE TO CONTINUE ; Commands, help, Logout : "
    ).lower()

    if command_checker == "help" or command_checker == "commands":
        time.sleep(1)
        print(Fore.GREEN + "COMMANDS AVAILABLE :", Fore.WHITE + 
        """
help - Shows all currently available commands
info - shows information about CLI
version - shows VECToR current Version
whoami - shows user's info 
status - shows current status
time - shows the current time
calculator - opens build-in calculator
google - opens google
youtube - opens youtube
website - opens a website of your choice
song - plays a song of your choice 
fun - shows fun commands
clear - clears the screen
exit - exit the commands
shutdown - turns off the system
locksystem - locks the CLI""")
        print(" ")

        while True:
            commands = input(f"{username}@Vector > ").lower()

            if commands == "status":
                print("LOADING THE CURRENT STATUS...")
                time.sleep(2)
                print(" | VECToR is Running Normally | ")
                print(" ")

            elif commands == "time":
                print("CURRENT TIME :", time.strftime("%H:%M:%S"))
                print(" ")
            
            elif commands == "whoami":
                print(f"You are {username}")
                print(" ")
        
            elif commands == "calculator":
                n1 = float(input("ENTER NUMBER 1 : "))
                n2 = float(input("ENTER NUMBER 2 : "))
                task = input("TASK (add, subtract, multiply, divide) : ").lower()

                if task == "add":
                    print("RESULT =", n1 + n2)
                elif task == "subtract":
                    print("RESULT =", n1 - n2)
                elif task == "multiply":
                    print("RESULT =", n1 * n2)
                elif task == "divide":
                    print("RESULT =", n1 / n2)
                else:
                    print(Fore.LIGHTRED_EX + "ERROR : TASK NOT RECOGNISED")
                print(" ")

            elif commands == "fun":
                print("COMMANDS AVAILABLE : jokes, uglymeter")
                fun_cmd = input("Enter a FUN COMMAND : ").lower()

                if fun_cmd == "jokes":
                    jokes = [
                        "Why did the bicycle fall over? Because it was two tired. 😂",
                        "Why don’t eggs tell jokes? They’d crack each other up. 😂",
                        "What do you call fake spaghetti? An impasta. 😂",
                        "Why did the math book look sad? Because it had too many problems. 😂",
                        "Why did the computer go to sleep? Because it was tired. 😂"
                    ]
                    print(random.choice(jokes))
                elif fun_cmd == "uglymeter":
                    random_number = random.randint(1, 100)
                    print(f"You Are {random_number}% Ugly! XD 😂")
                print(" ")

            elif commands == "google":
                print("Opening Google...")
                time.sleep(2)
                webbrowser.open("https://google.com")
                print(" ")
            
            elif commands == "youtube":
                print("Opening Youtube...")
                time.sleep(2)
                webbrowser.open("https://youtube.com")
                print(" ")

            elif commands == "website":
                website_url = input("Enter The Website URL : ")
                if not website_url.startswith("http"):
                    website_url = "https://" + website_url
                webbrowser.open(website_url)
                print(" ")

            elif commands == "song":
                song = input("Enter Song Name: ").strip()
                print(f"Playing {song}...")
                time.sleep(2)
                pywhatkit.playonyt(song)
                print(" ")

            elif commands == "info":
                print(
                    f"Hey {username} I am VECToR, An intelligent command-line assistant that bridges user commands with automated actions."
                )
                print(" ")
            
            elif commands == "version":
                print("Current VERSION : 2.0")
                print(" ")
            
            elif commands == "help":
                print(Fore.GREEN + "COMMANDS AVAILABLE :", Fore.WHITE + 
                """
help - Shows all currently available commands
info - shows information about CLI
version - shows VECToR current Version
whoami - shows user's info 
status - shows current status
time - shows the current time
calculator - opens build-in calculator
google - opens google
youtube - opens youtube
website - opens a website of your choice
song - plays a song of your choice 
fun - shows fun commands
clear - clears the screen
exit - exit the commands
shutdown - turns off the system
locksystem - locks the entire system""")

            elif commands == "clear":
                os.system("cls")

            elif commands == "exit":
                print("EXITING...")
                time.sleep(2)
                os.system("cls")
                break

            elif commands == "shutdown":
                print("Shutting Down The System...")
                time.sleep(3)
                sys.exit()

            elif commands == "locksystem":
                print("Locking the Entire System...")
                locksystem_cmd = input("Enter the Current Password : ")
                if locksystem_cmd == password:
                    sys.exit()
                else:
                    print("Enter the Correct Password")

            else:
                print(Fore.LIGHTRED_EX + "ERROR : Please Enter A Valid Command")
                print(" ")

    elif command_checker == "logout":
        password_checker = input("ENTER YOUR ACC PASSWORD : ")

        if password_checker == password:
            print("LOGGING OUT...")
            time.sleep(2)
            os.system("cls")
            break   
        else:
            print(Fore.LIGHTRED_EX + "ERROR : PLEASE ENTER THE CORRECT PASSWORD")
            time.sleep(2)
            os.system("cls")

    else:
        print(Fore.LIGHTRED_EX + "ERROR : Invalid option")
        time.sleep(2)
        os.system("cls")
