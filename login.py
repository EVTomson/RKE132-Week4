#meie ülesanne on luua lihtne vorm kasutaja andmete kontrollimiseks - nimelt kasutajanime ja parooli kontroll.    

username = input("Sisesta kasutajanimi:")
password = input("Sisesta parool:")

""" if username == "user":
    if password == "123":
        print("Welcome!")
    else:
        print("Access denied!")
else:
    print("Access denied!")
 """

""" if username == "user" and password == "123":
    print("Welcome!")
else:
    print("Acess denied.") """

if username != "user" or password != "123":
    print("Access denied.")
else:
    print("Welcome!")