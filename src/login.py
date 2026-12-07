import json
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

ph = PasswordHasher()

def loginn():
    email = input("Masukan Email Anda: ")
    password = input("Masukan Pasword Anda: ")

    with open("database/user.json", "r") as file:
        users = json.load(file)


    for user in users:
        if user["email"] == email:

            try:
                ph.verify(user["pasword"], password)
                print("Login Berhasil!")

            except VerifyMismatchError:
                print("Password Salah!")

            return

    print("Email Tidak Ditemukan")


            