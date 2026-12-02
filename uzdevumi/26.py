"""Elza Dumpe, 02.12.2026, uzvarēt"""
vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))
#formula aprēķina rezultatīvo punktu skaitu, kas iegūts duelī, ņemot vērā uzbrukuma spēku un veiksmes koeficientu

rezultats = (speks ** 2) * veiksme // 2

print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")


