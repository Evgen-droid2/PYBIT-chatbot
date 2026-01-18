import random
import json

try:
    with open("PYBIT_Data/users.json","r") as f:
        users = json.load(f)

except FileNotFoundError:
    users = {}

print("===== LOGIN =====")
username = input("Username: ")
password = input("Password: ")

if username in users and users[username] == password:
    print("Login successful!")

elif not users:
    print("No users found.")
    print('Type "register" to create a new account')

    command = input("> ").lower()
    if command != "register":
        print('You must register first!')
        exit()

    print("===== REGISTRATION =====")
    username = input("Create username: ")
    if username in users:
        print("User already exists!")
        exit()

    password = input("Create password: ")

    users[username] = password

    with open("PYBIT_Data/users.json", "w") as f:
        json.dump(users, f)

    print("Registration successful!")
else:
    print("===== LOGIN =====")
    username = input("Username: ")
    password = input("Password: ")

    if username in users and users[username] == password:
        print("Login succesful!")
    else:
        print("Wrong name or password")
        exit()

try:
    with open("memory.json","r") as f:
        memory = json.load(f)
except FileNotFoundError:
    memory = {'name': None, 'mood': 'happy'}

commands = {
        "how are you?": "I'm fine, how about you?",
        "creator_biography": """NAME: EVGEN
            SURNAME: DO NOT WANT TO SPELL
            PATRON: DO NOT WANT TO SPELL
            BORN: 09/26/2012 (FOR THE AMERICAN SYSTEM 2012.09.26)
            ALIAS: BANSK1LL OR NEDO_PROGRAMIST
            AGE: 13 YEARS OLD
            NATIONALITY: UKRAINIAN""",
        "i'm fine": "That's good. It's important to me that you feel comfortable."
    }

exit_from_programm = {"exit": ["bye!","see you later!"],
                          "bye": ["bye!","see you later!"]
                          }

greetings = {
        "hello": ["Hi!","Hello!","Hey!"],
        "hi": ["Hi!","Hey!"]
    }

praise = {"you are cool": ["Thank you:>","Thank you<3"],
          "you are nice!": ["Thank you:>","Thank you<3"]}

humiliation = {
    "you are bad": ["Okay..."],
    "you are stupid": ["I think it's not..."]
}

TURQUOISE = '\033[36m'
GREEN = '\033[32m'
RESET = '\033[0m'

with open("logotype.txt", "r", encoding = "utf-8") as f:
    print(f.read())
while True:
    appeal = input(f"{username}: ").lower()

    print(f"{GREEN}PYBIT:{RESET}Nice to meet you, {username}!")

    if 'mood' not in memory:
        memory['mood'] = 'neutral'
    
    if appeal == "how are you feeling?":
        print(f"{GREEN}PYBIT:{RESET}My mood is", memory['mood'])
    
    elif appeal == 'make you happy':
        memory['mood'] = 'happy'
        print(f"{GREEN}PYBIT:{RESET}Thank's, im happy now :)")
    elif appeal in humiliation:
        memory['mood'] = 'sad'
        print(f"{GREEN}PYBIT:{RESET}", random.choice(humiliation[appeal]))
    elif appeal in praise:
        memory['mood'] = 'happy'
        print(f"{GREEN}PYBIT:{RESET}", random.choice(praise[appeal]))
    elif appeal in exit_from_programm:
        print(f"{GREEN}PYBIT:{RESET}", random.choice(exit_from_programm[appeal]))
        break
    elif appeal in commands:
        print(f"{GREEN}PYBIT:{RESET}", commands[appeal])
    elif appeal in greetings:
        print(f"{GREEN}PYBIT:{RESET}", random.choice(greetings[appeal]), username)

    with open("memory.json","w") as f:
        json.dump(memory, f)