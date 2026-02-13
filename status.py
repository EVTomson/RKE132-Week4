#kirjuta programm, mis kontrollib liendi staatist tema kulutuste põhjal 

#kui lient on kulutanud vähemalt 5000€, siis ta staatus on platinum.
#kui vähemalt 1000€, siis gold 
#kui vähemalt 500€, siis silver
#kui 100€, siis bronze
#kui alla 100€, siis tavaline klient 

spent = int(input("Mitu € sa meie juures kulutasid?:"))

""" if spent >= 5000:
    print("Platinum")
elif spent >= 1000:
    print("Gold")
elif spent >= 500:
    print("Silver")
elif spent >= 100:
    print("Bronze")
else:
    print("Tavaline klient") """

if spent < 100:
    print("Tavaline klient")
elif spent >= 100 and spent < 500:
    print("Bronze")
elif spent >= 500 and spent < 1000:
    print("Silver")
elif spent >= 1000 and spent < 5000:
    print("Gold")
else:
    print("Platinum")