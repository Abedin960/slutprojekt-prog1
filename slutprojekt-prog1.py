antal_elever = int(input("Hur många elver? "))
antal_prov = int(input("Hur många prov? "))

namn_lista = []
resultat_lista = []

for i in range(antal_elever):
    namn = input("Elevens namn: ")
    namn_lista.append(namn)

    resultat = input("skriv provresultat (separarera med mellanslag):")
    resultat = list(map(float, resultat.split()))
    resultat_lista.append(resultat)

print("\n--- Elevernas resultat ---")

for i in range(antal_elever):
    print(namn_lista[i], ":", resultat_lista[i])

print("\n--- medel per prov ---")

for j in range(antal_prov):
    summa = 0
    for i in range(antal_elever):
        summa += resultat_lista[i][j]

    medel = summa / antal_elever
    print("Prov", j + 1, "medel:", medel)