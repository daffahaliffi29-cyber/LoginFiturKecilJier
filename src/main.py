import regis

while True:
    print("======= MENU =======")
    print("1. Registrasi Akun")
    print("2. Login")
    print("3. Exit")

    pilihan = input("Mau yang mana hayo: ")

    if pilihan == "1":
        regis.register()

    elif pilihan == "2":
        print("appppppp")

    elif pilihan == "3":
        break

    else:
        print("Pilihan tidak valid")