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



""" frm_yesNo = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
frm_yesNo.grid(row=4, column=8)
lbl_yesNo = tk.Label(master=frm_yesNo, text="", width=15, height=3)
lbl_yesNo.pack(fill=tk.X)
self.lblYesNo = lbl_yesNo
frm_yesNoButtons = tk.Frame(master=frm_yesNo, relief=tk.RAISED, borderwidth=1)
frm_yesNoButtons.rowconfigure(0, minsize=1)
frm_yesNoButtons.columnconfigure([0,1], minsize=1)
frm_yesNoButtons.pack(padx=2, pady=2)
btn_yes = Button(master=frm_yesNoButtons, width=50, bg="grey", fg="black", text="", command=self.svaretErJa)
btn_yes.grid(row=0, column=0, padx=2, pady=2)
self.btnYes = btn_yes
btn_no = Button(master=frm_yesNoButtons, width=50, bg="grey", fg="white", text="", command=self.svaretErNej)
btn_no.grid(row=0, column=1, padx=2, pady=2)
self.btnNo = btn_no """

""" if toEns and not self.aktivSpiller.erLigeKommetUd:
    print("Du slog to ens, så det er din tur igen")
    # KUN TRE GANGE - Programmer det!!!
else:
    print("Slog ikke to ens. Aktiv Spiller nummer %s." %self.aktivSpillerNo)
    self.aktivSpiller.erLigeKommetUd = False
    self.aktivSpillerNo = (self.aktivSpillerNo + 1) % self.antalSpillere
    self.aktivSpiller = self.spillere[self.aktivSpillerNo]
    print("Aktiv Spiller nummer %s." %self.aktivSpillerNo)
    print("Aktiv spiller navn: %s" %self.spillere[self.aktivSpillerNo].navn)
    while self.aktivSpiller.bankerot:
        self.aktivSpillerNo = (self.aktivSpillerNo + 1) % self.antalSpillere
        print("Han var bankerot. Aktiv Spiller nummer %s." %self.aktivSpillerNo)
        print("Han var bankerot. Aktiv spiller navn: %s" %self.spillere[self.aktivSpillerNo].navn)
        self.aktivSpiller = self.spillere[self.aktivSpillerNo] """

# self.felter[6].lbl["text"] = "NEW!!!"
# self.felter[6].lbl["fg"] = "red"
# self.felter[8].piece_pl[0]["fg"] = "red"
# self.felter[18].piece_pl[1]["fg"] = "blue"
# self.felter[19].piece_pl[2]["fg"] = "green"
# self.felter[24].piece_pl[3]["fg"] = "magenta"

""" for player in self.spillere:
    frm1_player = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
    frm1_player.grid(row=2, column=3+j, padx=3, pady=0)
    lbl_player_name = tk.Label(master=frm1_player, text=f"{player.navn}", bg=player.farve, width=13)
    lbl_player_name.pack(fill=tk.X)
    lbl_player_account = tk.Label(master=frm1_player, text=f"{player.konto}", width=13)
    lbl_player_account.pack(fill=tk.X)
    player.lbl_account = lbl_player_account
    lbl_player_assets = tk.Label(master=frm1_player, text=f"{player.formue}", width=13)
    lbl_player_assets.pack(fill=tk.X)
    player.lbl_assets = lbl_player_assets

    frm2_player = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1, width=13)
    frm2_player.grid(row=3, column=3+j, padx=3, pady=0)
    lbl_player_numRealEstates = tk.Label(master=frm2_player, text=f"{player.totalAntalGrunde}", width=13)
    lbl_player_numRealEstates.pack(fill=tk.X)
    player.lbl_numRealEstates = lbl_player_numRealEstates
    lbl_player_priceRealEstates = tk.Label(master=frm2_player, text=f"{player.koebsPrisGrunde}", width=13)
    lbl_player_priceRealEstates.pack(fill=tk.X)
    player.lbl_priceRealEstates = lbl_player_priceRealEstates
    lbl_player_numRealEstatesPledged = tk.Label(master=frm2_player, text=f"{player.antalGrundePantsat}", width=13)
    lbl_player_numRealEstatesPledged.pack(fill=tk.X)
    player.lbl_numRealEstatesPledged = lbl_player_numRealEstatesPledged

    frm3_player = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
    frm3_player.grid(row=4, column=3+j, padx=3, pady=0)
    lbl_player_numGroups = tk.Label(master=frm3_player, text=f"{player.antalGrupper}", width=13)
    lbl_player_numGroups.pack(fill=tk.X)
    player.lbl_numGroups = lbl_player_numGroups
    lbl_player_numHouses = tk.Label(master=frm3_player, text=f"{player.totalAntalHuse}", width=13)
    lbl_player_numHouses.pack(fill=tk.X)
    player.lbl_numHouses = lbl_player_numHouses
    lbl_player_priceHouses = tk.Label(master=frm3_player, text=f"{player.koebsPrisHuse}", width=13)
    lbl_player_priceHouses.pack(fill=tk.X)
    player.lbl_priceHouses = lbl_player_priceHouses

    frm4_player = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
    frm4_player.grid(row=5, column=3+j, padx=3, pady=0)
    lbl_player_imprisoned = tk.Label(master=frm4_player, text=f"{player.faengslet}", width=13)
    lbl_player_imprisoned.pack(fill=tk.X)
    player.lbl_imprisoned = lbl_player_imprisoned
    lbl_player_roundsInPrison = tk.Label(master=frm4_player, text=f"{player.antalRunderIFaengsel}", width=13)
    lbl_player_roundsInPrison.pack(fill=tk.X)
    player.lbl_roundsInPrison = lbl_player_roundsInPrison
    lbl_player_numPardonCards = tk.Label(master=frm4_player, text=f"{player.antalBenaadningsKort}", width=13)
    lbl_player_numPardonCards.pack(fill=tk.X)
    player.lbl_numPardonCards = lbl_player_numPardonCards

    frm5_player = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
    frm5_player.grid(row=6, column=3+j, padx=3, pady=0)
    lbl_player_lastRoll = tk.Label(master=frm5_player, text=f"{player.slag}", width=13)
    lbl_player_lastRoll.pack(fill=tk.X)
    player.lbl_lastRoll = lbl_player_lastRoll
    lbl_player_currentField = tk.Label(master=frm5_player, text=f"{player.feltnr}", width=13)
    lbl_player_currentField.pack(fill=tk.X)
    player.lbl_currentField = lbl_player_currentField
    lbl_player_destination = tk.Label(master=frm5_player, text=f"{player.tilFelt}", width=13)
    lbl_player_destination.pack(fill=tk.X)
    player.lbl_destination = lbl_player_destination

    frm6_player = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
    frm6_player.grid(row=7, column=3+j, padx=3, pady=0)
    txt_player_message = tk.Text(master=frm6_player, width=self.player_message_width, height=self.player_message_height)
    txt_player_message.pack()
    txt_player_message.insert(tk.END, f"{player.besked}")
    player.txtPlayerMessage = txt_player_message """

""" sp.lbl_account["text"] = f"{sp.konto}"
sp.lbl_assets["text"] = f"{sp.formue}"

sp.lbl_numRealEstates["text"] = f"{sp.totalAntalGrunde}"
sp.lbl_priceRealEstates["text"] = f"{sp.koebsPrisGrunde}"
sp.lbl_numRealEstatesPledged["text"] = f"{sp.antalGrundePantsat}"

sp.lbl_numGroups["text"] = f"{sp.antalGrupper}"
sp.lbl_numHouses["text"] = f"{sp.totalAntalHuse}"
sp.lbl_priceHouses["text"] = f"{sp.koebsPrisHuse}"

sp.lbl_imprisoned["text"] = f"{sp.faengslet}"
sp.lbl_roundsInPrison["text"] = f"{sp.antalRunderIFaengsel}"
sp.lbl_numPardonCards["text"] = f"{sp.antalBenaadningsKort}"

sp.lbl_lastRoll["text"] = f"{sp.slag}"
sp.lbl_currentField["text"] = f"{sp.feltnr}"
sp.lbl_destination["text"] = f"{sp.tilFelt}"

sp.txtPlayerMessage.delete("1.0", tk.END)
sp.txtPlayerMessage.insert("1.0", f"{sp.besked}") """
