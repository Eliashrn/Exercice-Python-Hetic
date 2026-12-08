for temperature in [-3, 0, 15, 31]:
    if temperature < 0:
        ressenti = "gel"
    elif temperature < 15:
        ressenti = "froid"
    elif temperature < 25:
        ressenti = "doux"
    else:
        ressenti = "chaud"
    print(f"{temperature} °C : {ressenti}")

print()

for annee in [2024, 1900, 2000]:
    if (annee % 4 == 0 and annee % 100 != 0) or annee % 400 == 0:
        print(f"{annee} : bissextile")
    else:
        print(f"{annee} : non bissextile")
