#es1

A = {"Anna", "Luca", "Marco"}
B = {"Sara", "Luca", "Marco"}

print("Entrambi:", A & B)
print("SoloA: ", A - B)
print("Unici: ", len(A | B))

#es2

import random

numeri = {random.randint(1, 20) for _ in range(10)}
print("Set casuale: ", numeri)

#es3

frase = "ciao come stai ciao tutto bene"
parole = frase.split()
conteggio = {}
for p in parole:
    conteggio[p] = conteggio.get(p,0) + 1
print("Conteggio: ", conteggio)

#es4

d = {"a": 1, "b": 2, "c": 3}
inverso = {v:k for k,v in d.items()}
print("Inverso: ", inverso)

#es5

chiavi = ["Nome", "eta", "citta"]
valori = ["Anna", "25", "Roma"]

d = dict(zip(chiavi, valori))
print("Dizionario: ", d)

#es6

parole = ["ciao", "Come", "va", "oggi", "tutto", "bene", "grazie"]
gruppi = {}
for p in parole:
    gruppi.setdefault(len(p), []).append(p)
print("Raggruppate: ", gruppi)

#es7

testo = "programmazione"
frequenza = {}
for c in testo:
    frequenza[c] = frequenza.get(c,0) + 1
print("Frequenza: ", frequenza)