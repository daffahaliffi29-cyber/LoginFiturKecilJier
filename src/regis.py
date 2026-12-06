import json
import string
from argon2 import PasswordHasher

ph = PasswordHasher()

def register():

    email = input("Masukan Email Anda : ")
    
    while True:
        pasword = input("masukan pasword : ")

        if len(pasword) < 8:
            print("pasword minimal memiliki 8 karakter")

        elif not any(char.isupper() for char in pasword):
            print("pasword harus memiliki huruf kapital")

        elif not any(char.islower() for char in pasword):
            print("pasword harus memiliki huruf kecil")

        elif not any(char.isdigit() for char in pasword):
            print("pasword harus memiliki angka")

        elif not any(not char.isalnum() for char in pasword):
            print("pasword harus memiliki simbol")

        else:
            break

    pasword = ph.hash(pasword)


    data_user = {
         "email" : email,
         "pasword" : pasword,
      
}

    with open("database/user.json", "r") as file:
        users = json.load(file)

    users.append(data_user)

    with open("database/user.json", "w") as file:
        json.dump(users, file, indent=4)


register