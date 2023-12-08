from raflebaeger import RafleBaeger
from spiller import Spiller
from felter.gade import Gade
from felter.bryggeri import Bryggeri
from felter.faengsel import Faengsel
from felter.faengsles import Faengsles
from felter.helle import Helle
from felter.lykken import Lykken
from felter.rederi import Rederi
from felter.skat import Skat
from felter.start import Start
from gruppe import Gruppe
from initierGrundeGrupper import initierGrupper
from initierGrundeGrupper import initierFelter


grupper = initierGrupper()
for gruppe in grupper:
    print("Gruppenavn: %s. Gruppenr: %s" %(gruppe.navn, gruppe.nummer))
print("***********************")

banken = Spiller("Banken", 100000, "sort")
grupper, felter = initierFelter(grupper, banken)

for gruppe in grupper:
    print("Gruppenavn: %s. Gruppenr: %s" %(gruppe.navn, gruppe.nummer))
    for f in gruppe.deltagere:
        print("Feltnavn: %s. Gruppenavn: %s. Felt Farve: %s." %(f.navn, f.gruppe.navn, f.farve))
print("***********************")
for felt in felter:
    if felt.feltType in ("Rederi", "Bryggeri"):
        print("Feltnavn: %s. Gruppenavn: %s. Felt Farve: %s." %(felt.navn, felt.gruppe.navn, felt.farve))
        for lr in felt.leje:
            print("Lejerate: %s" %lr)
    elif felt.feltType == "Gade":
        print("GADE. Feltnavn: %s. Gruppenavn: %s. Felt Farve: %s. Huspris: %s. Ejer: %s." %(felt.navn, felt.gruppe.navn, felt.farve, felt.husPris, felt.ejer.navn))
        for lr in felt.leje:
            print("Lejerate: %s" %lr)
    else:
        print("Feltnavn: %s. Felt Farve: %s. Type: %s." %(felt.navn, felt.farve, felt.feltType))
print("***********************")
print("***********************")

antalSpillere = input("Antal spillere?")
spillere = []
for _ in range(int(antalSpillere)):
    navn = input("Navn? ")
    farve = input("Farve? ")
    spillere.append(Spiller(navn, 0, farve))

print("Spiller 1: %s. Felt: %s." %(spillere[0].navn, spillere[0].feltnr))

Raf = RafleBaeger(2)
Raf.ryst()
print("Terning 1: %s. Terning 2: %s" %(Raf.terninger[0].vaerdi, Raf.terninger[1].vaerdi))

