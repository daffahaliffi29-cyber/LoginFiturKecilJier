import json
import string

def register():

    email = input("Masukan Email Anda : ")
    
    while True:
        pasword = input("masukan pasword : ")

        if len(pasword) < 8:
            print("pasword minimal memiliki 8 karakter")

        elif not any(char.isupper() for char in pasword):
            print("pasword harus memiliki huruf kapital")
    
    