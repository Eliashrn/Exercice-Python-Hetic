temperatures = [12.5, 14, 9.5, 17, 21, 19.5, 11]


def moyenne(liste):
    return sum(liste) / len(liste)


print(f"Moyenne : {moyenne(temperatures):.2f}")
print(f"Min : {min(temperatures)} / Max : {max(temperatures)}")

jours_chauds = 0
for temperature in temperatures:
    if temperature > 15:
        jours_chauds += 1
print(f"Jours > 15 °C : {jours_chauds}")

fahrenheit = [round(c * 9 / 5 + 32, 1) for c in temperatures]
print(f"Fahrenheit : {fahrenheit}")

for i, temperature in enumerate(temperatures):
    print(f"Jour {i + 1} : {temperature} °C")
