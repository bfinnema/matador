import random
import math
import tkinter as tk
from functools import partial
from tkmacosx import Button
from time import sleep
from initierGrundeGrupper import initierGrupper
from initierGrundeGrupper import initierGrupper
from initierGrundeGrupper import initierFelter
from initierProevLykken import initierProevLykkenStak
from spiller import Spiller
from raflebaeger import RafleBaeger
from gamedatabase import GameDatabase

class MatadorSpil(object):

    def __init__(self, spil):
        self.game_db = GameDatabase()
        self.db_game = spil
        self.banken = Spiller("Banken", spil["bank"]["account"], "black", 10)
        self.spillere = self.initierSpillere(spil["players"])
        self.grupper = initierGrupper(spil["groups"], self.banken, self.spillere)
        self.grupper, self.felter = initierFelter(spil["fields"], self.grupper, self.banken, self.spillere)
        self.proevLykkenStak = initierProevLykkenStak()
        random.shuffle(self.proevLykkenStak)
        self.antalSpillere = len(self.spillere)
        self.aktivSpiller = self.spillere[spil["activePlayer"]]
        self.aktivSpillerNo = spil["activePlayer"]
        self.rafleBaeger = RafleBaeger(2)
        self.spilletErSlut = False
        self.mRound = 0   # INTRODUCE THIS IN THE DB
        self.terningKast = [0,0]
        self.terningSum = 0
        self.toEns = False

        self.fieldWidth = 130
        self.numHorizontal = 11
        self.numVertical = 9
        self.totalNumFields = 40
        self.player_message_width = 18
        self.player_message_height = 6

        self.player_pieces = ["A", "B", "C", "D"]

        self.window = tk.Tk()
        self.window.title("Matador")
        i = 0
        for field in self.felter:
            # print(field.navn, field.farve, field.fontFarve)
            if i < self.numHorizontal:
                field_row = 0
                field_column = i
            elif self.numHorizontal <= i <= self.numHorizontal+self.numVertical:
                field_row = i - self.numHorizontal + 1
                field_column = self.numHorizontal - 1
            elif self.numHorizontal+self.numVertical < i < self.numHorizontal*2 + self.numVertical:
                field_row = self.numVertical + 1
                field_column = len(self.felter) - self.numVertical - i - 1
            else:
                field_row = len(self.felter) - i
                field_column = 0

            frm_field = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
            frm_field.grid(row=field_row, column=field_column, padx=3, pady=2)
            btn_field = Button(master=frm_field, width=self.fieldWidth, bg=field.farve, fg=field.fontFarve, text=field.navn, command=partial(
                self.field_menu, i
            ))
            btn_field.pack(padx=2, pady=2)
            if field.feltType in ["Gade", "Rederi", "Bryggeri"]:
                lbl_field = tk.Label(master=frm_field, width=11, text=f"Ejer: {field.ejer.navn}", bg=field.ejer.farve, fg="white")
            else:
                lbl_field = tk.Label(master=frm_field, width=11, text=f"   ")
            lbl_field.pack(padx=2, pady=2)
            field.lbl = lbl_field
            frm_pieces = tk.Frame(master=frm_field, relief=tk.RAISED, borderwidth=1)
            frm_pieces.rowconfigure(0, minsize=1)
            frm_pieces.columnconfigure([0,1,2,3,4,5,6], minsize=1)
            frm_pieces.pack(padx=2, pady=2)
            lbl_pls = []
            for pl in range(0, 4):
                lbl_pl = tk.Label(master=frm_pieces, text=self.player_pieces[pl], fg="black", bg="black")
                lbl_pl.grid(row=0, column=pl)
                lbl_pls.append(lbl_pl)
            field.piece_pl = lbl_pls
            nh_bg = "black"
            nh_fg = "black"
            antalHuse = 0
            if field.feltType == "Gade":
                if field.antalHuse > 0:
                    nh_bg = field.farve
                    nh_fg = field.fontFarve
                    antalHuse = field.antalHuse
            lbl_houses = tk.Label(master=frm_pieces, text=antalHuse, bg=nh_bg, fg=nh_fg)
            lbl_houses.grid(row=0, column=5)
            field.lblHouses = lbl_houses
            pledged_bg = "black"
            pledged_fg = "black"
            if field.feltType in ["Gade", "Rederi", "Bryggeri"]:
                if field.pantsat:
                    pledged_bg = "white"
                    pledged_fg = "red"
            lbl_pledged = tk.Label(master=frm_pieces, text="P", bg=pledged_bg, fg=pledged_fg)
            lbl_pledged.grid(row=0, column=6)
            field.lblPledged = lbl_pledged
            
            i += 1
        
        for sp in range(len(self.spillere)):
            if not self.spillere[sp].bankerot:
                self.felter[self.spillere[sp].feltnr].piece_pl[sp]["fg"] = self.spillere[sp].farve
                self.felter[self.spillere[sp].feltnr].piece_pl[sp]["bg"] = self.spillere[sp].farve

        frm1_players = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm1_players.grid(row=2, column=2, padx=3, pady=0)
        lbl_players_name = tk.Label(master=frm1_players, text=f"Spiller:", anchor="w", width=15)
        lbl_players_name.pack()
        lbl_players_account = tk.Label(master=frm1_players, text=f"Konto:", anchor="w", width=15)
        lbl_players_account.pack()
        lbl_players_assets = tk.Label(master=frm1_players, text=f"Formue:", anchor="w", width=15)
        lbl_players_assets.pack()

        frm2_players = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm2_players.grid(row=3, column=2, padx=3, pady=0)
        lbl_players_numRealEstates = tk.Label(master=frm2_players, text=f"Antal grunde:", anchor="w", width=15)
        lbl_players_numRealEstates.pack()
        lbl_players_priceRealEstates = tk.Label(master=frm2_players, text=f"Total Pris for grunde:", anchor="w", width=15)
        lbl_players_priceRealEstates.pack()
        lbl_players_numRealEstatesPledged = tk.Label(master=frm2_players, text=f"Antal grunde pantsat:", anchor="w", width=15)
        lbl_players_numRealEstatesPledged.pack()

        frm3_players = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm3_players.grid(row=4, column=2, padx=3, pady=0)
        lbl_players_numGroups = tk.Label(master=frm3_players, text=f"Antal grupper:", anchor="w", width=15)
        lbl_players_numGroups.pack()
        lbl_players_numHouses = tk.Label(master=frm3_players, text=f"Antal Huse:", anchor="w", width=15)
        lbl_players_numHouses.pack()
        lbl_players_priceHouses = tk.Label(master=frm3_players, text=f"Total Pris for huse:", anchor="w", width=15)
        lbl_players_priceHouses.pack()

        frm4_players = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm4_players.grid(row=5, column=2, padx=3, pady=0)
        lbl_players_imprisoned = tk.Label(master=frm4_players, text=f"Fængslet?:", anchor="w", width=15)
        lbl_players_imprisoned.pack()
        lbl_players_roundsInPrison = tk.Label(master=frm4_players, text=f"Runder i fængsel:", anchor="w", width=15)
        lbl_players_roundsInPrison.pack()
        lbl_players_numPardonCards = tk.Label(master=frm4_players, text=f"Antal benådningskort:", anchor="w", width=15)
        lbl_players_numPardonCards.pack()

        frm5_players = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm5_players.grid(row=6, column=2, padx=3, pady=0)
        lbl_players_lastRoll = tk.Label(master=frm5_players, text=f"Sidste slag:", anchor="w", width=15)
        lbl_players_lastRoll.pack()
        lbl_players_currentField = tk.Label(master=frm5_players, text=f"Felt:", anchor="w", width=15)
        lbl_players_currentField.pack()
        lbl_players_destination = tk.Label(master=frm5_players, text=f"Til felt:", anchor="w", width=15)
        lbl_players_destination.pack()

        frm6_players = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm6_players.grid(row=7, column=2, padx=3, pady=0)
        lbl_players_lastRoll = tk.Label(master=frm6_players, text=f"Gældssanering / Udg", anchor="w", width=15)
        lbl_players_lastRoll.pack()
        lbl_players_currentField = tk.Label(master=frm6_players, text=f"Gæld:", anchor="w", width=15)
        lbl_players_currentField.pack()
        lbl_players_destination = tk.Label(master=frm6_players, text=f"Kreditor:", anchor="w", width=15)
        lbl_players_destination.pack()

        frm7_players = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm7_players.grid(row=8, column=2, padx=3, pady=0)
        txt_players_message = tk.Text(master=frm7_players, width=self.player_message_width, height=self.player_message_height)
        txt_players_message.pack()
        txt_players_message.insert(tk.END, "Besked til \nspilleren")

        self.frm1_player = []
        self.frm2_player = []
        self.frm3_player = []
        self.frm4_player = []
        self.frm5_player = []
        self.frm6_player = []
        self.frm7_player = []
        self.lbl_player_name = []
        self.lbl_player_account = []
        self.lbl_player_assets = []
        self.lbl_player_numRealEstates  = []
        self.lbl_player_priceRealEstates = []
        self.lbl_player_numRealEstatesPledged = []
        self.lbl_player_numGroups = []
        self.lbl_player_numHouses = []
        self.lbl_player_priceHouses = []
        self.lbl_player_imprisoned = []
        self.lbl_player_roundsInPrison = []
        self.lbl_player_numPardonCards = []
        self.lbl_player_lastRoll = []
        self.lbl_player_currentField = []
        self.lbl_player_destination = []
        self.lbl_player_reconstruction = []
        self.lbl_player_debt = []
        self.lbl_player_creditor = []
        self.txt_player_message = []

        j = 0
        player = self.spillere[0]
        for j in range(len(self.spillere)):
            for sp in self.spillere:
                if sp.nummer == j:
                    player = sp
                    print(f"spiller navn: {sp.navn}")

            self.frm1_player.append(tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1))
            self.frm1_player[j].grid(row=2, column=3+j, padx=3, pady=0)
            self.lbl_player_name.append(tk.Label(master=self.frm1_player[j], text=f"{player.navn}", bg=player.farve, width=13))
            self.lbl_player_name[j].pack(fill=tk.X)
            self.lbl_player_account.append(tk.Label(master=self.frm1_player[j], text=f"{str('{:,}'.format(player.konto)).replace(',','.')}", width=13))
            self.lbl_player_account[j].pack(fill=tk.X)
            self.lbl_player_assets.append(tk.Label(master=self.frm1_player[j], text=f"{str('{:,}'.format(player.formue)).replace(',','.')}", width=13))
            self.lbl_player_assets[j].pack(fill=tk.X)

            self.frm2_player.append(tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1))
            self.frm2_player[j].grid(row=3, column=3+j, padx=3, pady=0)
            self.lbl_player_numRealEstates.append(tk.Label(master=self.frm2_player[j], text=f"{player.totalAntalGrunde}", width=13))
            self.lbl_player_numRealEstates[j].pack(fill=tk.X)
            self.lbl_player_priceRealEstates.append(tk.Label(master=self.frm2_player[j], text=f"{player.koebsPrisGrunde}", width=13))
            self.lbl_player_priceRealEstates[j].pack(fill=tk.X)
            self.lbl_player_numRealEstatesPledged.append(tk.Label(master=self.frm2_player[j], text=f"{player.antalGrundePantsat}", width=13))
            self.lbl_player_numRealEstatesPledged[j].pack(fill=tk.X)

            self.frm3_player.append(tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1))
            self.frm3_player[j].grid(row=4, column=3+j, padx=3, pady=0)
            self.lbl_player_numGroups.append(tk.Label(master=self.frm3_player[j], text=f"{player.antalGrupper}", width=13))
            self.lbl_player_numGroups[j].pack(fill=tk.X)
            self.lbl_player_numHouses.append(tk.Label(master=self.frm3_player[j], text=f"{player.totalAntalHuse}", width=13))
            self.lbl_player_numHouses[j].pack(fill=tk.X)
            self.lbl_player_priceHouses.append(tk.Label(master=self.frm3_player[j], text=f"{player.koebsPrisHuse}", width=13))
            self.lbl_player_priceHouses[j].pack(fill=tk.X)

            self.frm4_player.append(tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1))
            self.frm4_player[j].grid(row=5, column=3+j, padx=3, pady=0)
            self.lbl_player_imprisoned.append(tk.Label(master=self.frm4_player[j], text=f"{player.faengslet}", width=13))
            self.lbl_player_imprisoned[j].pack(fill=tk.X)
            self.lbl_player_roundsInPrison.append(tk.Label(master=self.frm4_player[j], text=f"{player.antalRunderIFaengsel}", width=13))
            self.lbl_player_roundsInPrison[j].pack(fill=tk.X)
            self.lbl_player_numPardonCards.append(tk.Label(master=self.frm4_player[j], text=f"{player.antalBenaadningsKort}", width=13))
            self.lbl_player_numPardonCards[j].pack(fill=tk.X)

            self.frm5_player.append(tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1))
            self.frm5_player[j].grid(row=6, column=3+j, padx=3, pady=0)
            self.lbl_player_lastRoll.append(tk.Label(master=self.frm5_player[j], text=f"0, 0", width=13))
            # self.lbl_player_lastRoll.append(tk.Label(master=self.frm5_player[j], text=f"{player.slag[0]}, {player.slag[1]}", width=13))
            self.lbl_player_lastRoll[j].pack(fill=tk.X)
            self.lbl_player_currentField.append(tk.Label(master=self.frm5_player[j], text=f"{player.feltnr}", width=13))
            self.lbl_player_currentField[j].pack(fill=tk.X)
            self.lbl_player_destination.append(tk.Label(master=self.frm5_player[j], text=f"{player.tilFelt}", width=13))
            self.lbl_player_destination[j].pack(fill=tk.X)

            rekon_tekst = "NEJ"
            rekon_bg = "DimGray"
            rekon_fg = "white"
            rekon_creditor = ""
            if player.rekonstruerer:
                rekon_tekst = "JA"
                rekon_bg = "red"
                rekon_creditor = player.kreditor.navn

            self.frm6_player.append(tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1))
            self.frm6_player[j].grid(row=7, column=3+j, padx=3, pady=0)
            self.lbl_player_reconstruction.append(tk.Label(master=self.frm6_player[j], text=rekon_tekst, bg=rekon_bg, fg=rekon_fg, width=13))
            self.lbl_player_reconstruction[j].pack(fill=tk.X)
            self.lbl_player_debt.append(tk.Label(master=self.frm6_player[j], text=f"{player.skyldigBeløb}", bg=rekon_bg, fg=rekon_fg, width=13))
            self.lbl_player_debt[j].pack(fill=tk.X)
            self.lbl_player_creditor.append(tk.Label(master=self.frm6_player[j], text=rekon_creditor, bg=rekon_bg, fg=rekon_fg, width=13))
            self.lbl_player_creditor[j].pack(fill=tk.X)

            self.frm7_player.append(tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1))
            self.frm7_player[j].grid(row=8, column=3+j, padx=3, pady=0)
            self.txt_player_message.append(tk.Text(master=self.frm7_player[j], width=self.player_message_width, height=self.player_message_height))
            self.txt_player_message[j].pack()
            self.txt_player_message[j].insert(tk.END, f"{player.besked}")

            j +=1

        frm_dice = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm_dice.grid(row=3, column=8)
        btn_roll_dice = Button(master=frm_dice, width=self.fieldWidth, bg="orange", fg="black", text="Roll the Dice", command=self.roll_dice)
        btn_roll_dice.pack()
        frm_dices = tk.Frame(master=frm_dice, relief=tk.RAISED, borderwidth=1)
        frm_dices.rowconfigure(0, minsize=1)
        frm_dices.columnconfigure([0,1], minsize=1)
        frm_dices.pack(padx=2, pady=2)
        lbl_dice1 = tk.Label(master=frm_dices, text=f"0", width=5, height=3, bg="green", fg="white")
        lbl_dice1.grid(row=0, column=0, padx=2, pady=2)
        self.lbldice1 = lbl_dice1
        lbl_dice2 = tk.Label(master=frm_dices, text=f"0", width=5, height=3, bg="green", fg="white")
        lbl_dice2.grid(row=0, column=1, padx=2, pady=2)
        self.lbldice2 = lbl_dice2

        frm_currentPlayer = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm_currentPlayer.grid(row=2, column=8)
        lbl_current = tk.Label(master=frm_currentPlayer, text=f"Spiller nu:", width=13, bg="grey", fg="white")
        lbl_current.pack(fill=tk.X)
        lbl_cp = tk.Label(master=frm_currentPlayer, text=f"{self.aktivSpiller.navn}", width=13, bg=self.aktivSpiller.farve)
        lbl_cp.pack(fill=tk.X)
        self.lblCurrentPlayer = lbl_cp

        frm_bytte = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm_bytte.grid(row=4, column=8)
        btn_bytte = Button(master=frm_bytte, width=self.fieldWidth, bg="#2F4F4F", fg="white", text="Bytte Analyse", command=self.bytteAnalyse)
        btn_bytte.pack()

        frm_gem = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm_gem.grid(row=5, column=8)
        btn_gem = Button(master=frm_gem, width=self.fieldWidth, bg="#A52A2A", fg="white", text="Gem spil", command=self.saveGame)
        btn_gem.pack()

        frm_udgå = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm_udgå.grid(row=6, column=8)
        btn_udgå = Button(master=frm_udgå, width=self.fieldWidth, bg="#FF1493", fg="white", text="Udgå af spillet", command=self.udgårFrivilligt)
        btn_udgå.pack()

        frm_end_game = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm_end_game.grid(row=7, column=8)
        btn_end_game = Button(master=frm_end_game, width=self.fieldWidth, bg="purple", fg="white", text="AFSLUT SPIL", command=self.endGame)
        btn_end_game.pack()

        self.window.mainloop()
        pass

    def initierSpillere(self, players):
        spillere = []
        j = 0
        for player in players:
            spiller = Spiller(player["playerName"], player["account"], player["color"], j)
            spiller.feltnr = player["fieldNo"]
            spiller.slag = player["latestDiceRoll"]
            spiller.totalAntalHuse = player["numHouses"]
            spiller.koebsPrisHuse = player["priceHouses"]
            spiller.totalAntalGrunde = player["numRealEstates"]
            spiller.koebsPrisGrunde = player["priceRealEstates"]
            spiller.antalGrupper = player["numGroups"]
            spiller.antalGrundePantsat = player["numGroupsPledged"]
            spiller.antalGrundePantsat = player["numRealEstatesPledged"]
            spiller.vaerdiPantsat = player["valuePledged"]
            spiller.formue = player["assets"]
            spiller.faengslet = player["imprisoned"]
            spiller.antalRunderIFaengsel = player["numRoundsImprisoned"]
            spiller.erLigeKommetUd = player["justGotOut"]
            spiller.antalBenaadningsKort = player["numPardonCards"]
            spiller.proevLykkenRyk = player["tryYourLuckMoves"]
            # spiller.tilFelt = player["toField"]
            spiller.faarStartPenge = player["eligibleStartSubsidy"]
            spiller.TilAlleDeAndre = player["forTheOthers"]
            spiller.modtagFraDeAndre = player["receiveFromOthers"]
            spiller.auktion = player["auction"]
            spiller.bankerot = player["bankrupt"]
            spiller.skyldigBeløb = player["owedAmount"]
            spiller.kreditorNavn = player["creditor"]
            spiller.rekonstruerer = player["reconstruction"]
            spiller.harPasseretStart = player["didPassStart"]
            # spiller.besked = player["message"]
            spiller.spørgsmål = player["question"]
            spillere.append(spiller)
            j += 1
        for sp in spillere:
            if sp.kreditorNavn == "none":
                sp.kreditor = None
                print(f"{sp.navn} har ingen kreditor.")
            elif sp.kreditorNavn in ("banken", "Banken", "theBank"):
                sp.kreditor = self.banken
                print(f"{sp.navn}'s kreditor er {self.banken.navn}.")
            else:
                print(f"Initierer {sp.navn}'s kreditor. Kreditor Navn er {sp.kreditorNavn}")
                for sp2 in spillere:
                    if sp2.navn == sp.kreditorNavn:
                        print(f"Kreditor spiller er fundet: {sp2.navn}")
                        sp.kreditor = sp2

        return spillere
    
    def antalAktiveSpillere(self):
        aas = 0
        for spiller in self.spillere:
            if not spiller.bankerot:
                aas += 1
        return aas
    
    def opdaterSpillerData(self, sp):
        self.lbl_player_account[sp.nummer]["text"] = f"{str('{:,}'.format(sp.konto)).replace(',','.')}"
        self.lbl_player_assets[sp.nummer]["text"] = f"{str('{:,}'.format(sp.formue)).replace(',','.')}"

        self.lbl_player_numRealEstates[sp.nummer]["text"] = f"{sp.totalAntalGrunde}"
        self.lbl_player_priceRealEstates[sp.nummer]["text"] = f"{str('{:,}'.format(sp.koebsPrisGrunde)).replace(',','.')}"
        self.lbl_player_numRealEstatesPledged[sp.nummer]["text"] = f"{sp.antalGrundePantsat}"

        self.lbl_player_numGroups[sp.nummer]["text"] = f"{sp.antalGrupper}"
        self.lbl_player_numHouses[sp.nummer]["text"] = f"{sp.totalAntalHuse}"
        self.lbl_player_priceHouses[sp.nummer]["text"] = f"{str('{:,}'.format(sp.koebsPrisHuse)).replace(',','.')}"

        if sp.faengslet:
            prison_bg = "OrangeRed"
            prison_text = "JA"
        else:
            prison_bg = "DimGray"
            prison_text = "NEJ"

        self.lbl_player_imprisoned[sp.nummer]["text"] = prison_text
        self.lbl_player_imprisoned[sp.nummer]["bg"] = prison_bg
        self.lbl_player_roundsInPrison[sp.nummer]["text"] = f"{sp.antalRunderIFaengsel}"
        self.lbl_player_numPardonCards[sp.nummer]["text"] = f"{sp.antalBenaadningsKort}"

        self.lbl_player_lastRoll[sp.nummer]["text"] = f"{sp.slag[0]}, {sp.slag[1]}"
        self.lbl_player_currentField[sp.nummer]["text"] = f"{sp.feltnr}"
        self.lbl_player_destination[sp.nummer]["text"] = f"{sp.tilFelt}"

        rekon_tekst = "NEJ"
        rekon_bg = "DimGray"
        rekon_creditor = ""
        if sp.rekonstruerer:
            rekon_tekst = "Gældssanering"
            rekon_bg = "red"
            rekon_creditor = sp.kreditor.navn
        if sp.bankerot:
            rekon_tekst = "UDGÅET"
            rekon_bg = "OrangeRed"
            rekon_creditor = ""

        self.lbl_player_reconstruction[sp.nummer]["text"] = rekon_tekst
        self.lbl_player_reconstruction[sp.nummer]["bg"] = rekon_bg
        self.lbl_player_debt[sp.nummer]["text"] = f"{sp.skyldigBeløb}"
        self.lbl_player_debt[sp.nummer]["bg"] = rekon_bg
        self.lbl_player_creditor[sp.nummer]["text"] = rekon_creditor
        self.lbl_player_creditor[sp.nummer]["bg"] = rekon_bg

        self.txt_player_message[sp.nummer].delete("1.0", tk.END)
        self.txt_player_message[sp.nummer].insert("1.0", f"{sp.besked}")

        pass

    def opdaterTerninger(self, terningSlag):
        self.lbldice1["text"] = f"{terningSlag[0]}"
        self.lbldice2["text"] = f"{terningSlag[1]}"
        pass

    def saveGame(self):
        print(f"Saving game {self.db_game['name']}")
        j = 0
        for player in self.db_game["players"]:
            player["number"] = self.spillere[j].nummer
            player["account"] = self.spillere[j].konto
            player["fieldNo"] = self.spillere[j].feltnr
            player["latestDiceRoll"] = self.spillere[j].slag
            player["numHouses"] = self.spillere[j].totalAntalHuse
            player["priceHouses"] = self.spillere[j].koebsPrisHuse
            player["numRealEstates"] = self.spillere[j].totalAntalGrunde
            player["priceRealEstates"] = self.spillere[j].koebsPrisGrunde
            player["numGroups"] = self.spillere[j].antalGrupper
            player["numGroupsPledged"] = self.spillere[j].antalGrundePantsat
            player["numRealEstatesPledged"] = self.spillere[j].antalGrundePantsat
            player["valuePledged"] = self.spillere[j].vaerdiPantsat
            player["assets"] = self.spillere[j].formue
            player["imprisoned"] = self.spillere[j].faengslet
            player["numRoundsImprisoned"] = self.spillere[j].antalRunderIFaengsel
            player["justGotOut"] = self.spillere[j].erLigeKommetUd
            player["numPardonCards"] = self.spillere[j].antalBenaadningsKort
            player["tryYourLuckMoves"] = self.spillere[j].proevLykkenRyk
            player["toField"] = self.spillere[j].tilFelt
            player["eligibleStartSubsidy"] = self.spillere[j].faarStartPenge
            player["forTheOthers"] = self.spillere[j].TilAlleDeAndre
            player["receiveFromOthers"] = self.spillere[j].modtagFraDeAndre
            player["auction"] = self.spillere[j].auktion
            player["bankrupt"] = self.spillere[j].bankerot
            if self.spillere[j].kreditor != None:
                player["creditor"] = self.spillere[j].kreditor.navn
            else:
                player["creditor"] = "none"
            player["owedAmount"] = self.spillere[j].skyldigBeløb
            player["reconstruction"] = self.spillere[j].rekonstruerer
            player["didPassStart"] = self.spillere[j].harPasseretStart
            player["message"] = self.spillere[j].besked
            player["question"] = self.spillere[j].spørgsmål
            j += 1
        print(f"Saving players. Player 1 Account: {self.db_game['players'][0]['account']}.")
        self.game_db.savePlayersStatus(self.db_game["name"], self.db_game["players"])

        j = 0
        for field in self.db_game["fields"]:
            if field["fieldType"] in ("Housing", "Shipping", "Brewery", "Breweri"):
                field["owner"] = self.felter[j].ejer.navn
                field["pledged"] = self.felter[j].pantsat
                if field["fieldType"] in ("Housing"):
                    field["numHouses"] = self.felter[j].antalHuse
            print(f"Saving field: {self.db_game['fields'][j]['fieldName']}, ")
            if self.db_game['fields'][j]['fieldType'] in ("Housing", "Shipping", "Brewery", "Breweri"):
                print(f"... owned by {self.db_game['fields'][j]['owner']}")
            j += 1
        print(f"Saving Fields. Player 1 Account: {self.db_game['fields'][5]['owner']}.")
        self.game_db.saveFieldsStatus(self.db_game["name"], self.db_game["fields"])

        j = 0
        for group in self.db_game["groups"]:
            group["owner"] = self.grupper[j].ejer.navn
            group["ownsTwo"] = self.grupper[j].ejerTo
            group["ownerOfTwo"] = self.grupper[j].ejerAfTo.navn
            group["ownerOfOne"] = self.grupper[j].ejerAfEn.navn
            group["allSold"] = self.grupper[j].alleSolgt
            j += 1
        self.game_db.saveGroupsStatus(self.db_game["name"], self.db_game["groups"])

        self.db_game["bank"]["account"] = self.banken.konto
        self.game_db.saveBankStatus(self.db_game["name"], self.db_game["bank"])

        self.game_db.saveActivePlayer(self.db_game["name"], self.aktivSpillerNo)
            
        pass

    def savePlayer(self, sp):
        print(f"Gemmer spilleren {sp.navn}")
        if sp.kreditor != None:
            creditor = sp.kreditor.navn
        else:
            creditor = "none"
        player_query = { "name": self.db_game["name"], "players.playerName": sp.navn }
        newvalues = { 
            "$set": {
                    "players.$.account": sp.konto,
                    "players.$.fieldNo": sp.feltnr,
                    "players.$.latestDiceRoll": sp.slag,
                    "players.$.numHouses": sp.totalAntalHuse,
                    "players.$.priceHouses": sp.koebsPrisHuse,
                    "players.$.numRealEstates": sp.totalAntalGrunde,
                    "players.$.assets": sp.formue,
                    "players.$.priceRealEstates": sp.koebsPrisGrunde,
                    "players.$.numGroups": sp.antalGrupper,
                    "players.$.numGroupsPledged": sp.antalGrundePantsat,
                    "players.$.numRealEstatesPledged": sp.antalGrundePantsat,
                    "players.$.valuePledged": sp.vaerdiPantsat,
                    "players.$.assets": sp.formue,
                    "players.$.imprisoned": sp.faengslet,
                    "players.$.numRoundsImprisoned": sp.antalRunderIFaengsel,
                    "players.$.justGotOut": sp.erLigeKommetUd,
                    "players.$.numPardonCards": sp.antalBenaadningsKort,
                    "players.$.tryYourLuckMoves": sp.proevLykkenRyk,
                    "players.$.toField": sp.tilFelt,
                    "players.$.eligibleStartSubsidy": sp.faarStartPenge,
                    "players.$.forTheOthers": sp.TilAlleDeAndre,
                    "players.$.receiveFromOthers": sp.modtagFraDeAndre,
                    "players.$.auction": sp.auktion,
                    "players.$.bankrupt": sp.bankerot,
                    "players.$.owedAmount": sp.skyldigBeløb,
                    "players.$.creditor": creditor,
                    "players.$.reconstruction": sp.rekonstruerer,
                    "players.$.didPassStart": sp.harPasseretStart,
                    "players.$.message": sp.besked,
                    "players.$.question": sp.spørgsmål
                } 
            }
        self.game_db.game_collection.update_one(player_query, newvalues)
        pass

    def saveGroup(self, gruppe):
        print(f"Gemmer gruppen {gruppe.navn}")
        group_query = { "name": self.db_game["name"], "groups.groupName": gruppe.navn }
        newvalues = { 
            "$set": {
                    "groups.$.owner": gruppe.ejer.navn,
                    "groups.$.ownsTwo": gruppe.ejerTo,
                    "groups.$.ownerOfTwo": gruppe.ejerAfTo.navn,
                    "groups.$.ownerOfOne": gruppe.ejerAfEn.navn,
                    "groups.$.allSold": gruppe.alleSolgt
                } 
            }
        self.game_db.game_collection.update_one(group_query, newvalues)
        pass

    def saveField(self, felt):
        print(f"Gemmer feltet {felt.navn}")
        field_query = { "name": self.db_game["name"], "fields.fieldName": felt.navn }
        if felt.feltType == "Gade":
            newvalues = { 
                "$set": {
                        "fields.$.owner": felt.ejer.navn,
                        "fields.$.pledged": felt.pantsat,
                        "fields.$.numHouses": felt.antalHuse,
                        "fields.$.purchasePrice": felt.købsPris
                    } 
                }
        else:
            newvalues = { 
                "$set": {
                        "fields.$.owner": felt.ejer.navn,
                        "fields.$.pledged": felt.pantsat,
                        "fields.$.purchasePrice": felt.købsPris
                    } 
                }
        self.game_db.game_collection.update_one(field_query, newvalues)
        pass

    def saveBank(self):
        print(f"Gemmer bankens konto status, {self.banken.konto}")
        bank_query = { "name": self.db_game["name"] }
        newvalues = { "$set": {"bank.account": self.banken.konto} }
        self.game_db.game_collection.update_one(bank_query, newvalues)
        pass

    def saveActivePlayer(self):
        print(f"Gemmer aktiv spiller nummer, {self.aktivSpillerNo}")
        as_query = { "name": self.db_game["name"] }
        newvalues = { "$set": { "activePlayer": self.aktivSpillerNo } }
        self.game_db.game_collection.update_one(as_query, newvalues)
        pass

    def endGame(self):
        for l in self.lbl_player_name:
            l.destroy()
        for l in self.lbl_player_account:
            l.destroy()
        for l in self.lbl_player_assets:
            l.destroy()
        for l in self.lbl_player_numRealEstates:
            l.destroy()
        for l in self.lbl_player_priceRealEstates:
            l.destroy()
        for l in self.lbl_player_numRealEstatesPledged:
            l.destroy()
        for l in self.lbl_player_numGroups:
            l.destroy()
        for l in self.lbl_player_numHouses:
            l.destroy()
        for l in self.lbl_player_priceHouses:
            l.destroy()
        for l in self.lbl_player_imprisoned:
            l.destroy()
        for l in self.lbl_player_roundsInPrison:
            l.destroy()
        for l in self.lbl_player_numPardonCards:
            l.destroy()
        for l in self.lbl_player_lastRoll:
            l.destroy()
        for l in self.lbl_player_currentField:
            l.destroy()
        for l in self.lbl_player_destination:
            l.destroy()
        for l in self.txt_player_message:
            l.destroy()
        for l in self.frm1_player:
            l.destroy()
        for l in self.frm2_player:
            l.destroy()
        for l in self.frm3_player:
            l.destroy()
        for l in self.frm4_player:
            l.destroy()
        for l in self.frm5_player:
            l.destroy()
        for l in self.frm6_player:
            l.destroy()
        for l in self.frm7_player:
            l.destroy()
        self.frm1_player.clear()
        self.frm2_player.clear()
        self.frm3_player.clear()
        self.frm4_player.clear()
        self.frm5_player.clear()
        self.frm6_player.clear()
        self.frm7_player.clear()
        self.lbl_player_name.clear()
        self.lbl_player_account.clear()
        self.lbl_player_assets.clear()
        self.lbl_player_numRealEstates .clear()
        self.lbl_player_priceRealEstates.clear()
        self.lbl_player_numRealEstatesPledged.clear()
        self.lbl_player_numGroups.clear()
        self.lbl_player_numHouses.clear()
        self.lbl_player_priceHouses.clear()
        self.lbl_player_imprisoned.clear()
        self.lbl_player_roundsInPrison.clear()
        self.lbl_player_numPardonCards.clear()
        self.lbl_player_lastRoll.clear()
        self.lbl_player_currentField.clear()
        self.lbl_player_destination.clear()
        self.txt_player_message.clear()

        # self.saveGame()

        self.window.destroy()
        pass

    def udgårFrivilligt(self):
        self.udgå(self.aktivSpiller, False, None, False)

    def udgå(self, sp, tvunget, sourceWindow, fromOtherWindow):
        def startSalg():
            btn_afslut["state"] = "normal"
            btn_ja["state"] = "disabled"
            if not tvunget:
                btn_nej["state"] = "disabled"
            grunde, pantsatteGrunde, grundeMedHuse, aktiver = self.oversigtSpillersAktiver(sp)
            for g in grundeMedHuse:
                ah = g.gruppe.antalHuse()
                if ah > 0:
                    g.gruppe.sælgHuse(sp, ah, self.banken)
                    txt_udgår.insert(tk.END, f"Der blev solgt huse fra gruppen {g.gruppe.navn} med bl.a. {g.navn}.\n")
                    for deltager in g.gruppe.deltagere:
                        deltager.lblHouses["text"] = f"{deltager.antalHuse}"
                        if deltager.antalHuse > 0:
                            deltager.lblHouses["bg"] = deltager.farve
                            deltager.lblHouses["fg"] = deltager.fontFarve
                        else:
                            deltager.lblHouses["bg"] = "black"
                            deltager.lblHouses["fg"] = "black"
            grunde, pantsatteGrunde, grundeMedHuse, aktiver = self.oversigtSpillersAktiver(sp)
            for g in pantsatteGrunde:                              # Sælg alle pantsatte grunde til banken
                sp.saelgGrund(g, self.banken, self.banken, 0)
                txt_udgår.insert(tk.END, f"Grunden {g.navn}, som er pantsat, blev solgt til banken.\n")
                g.lbl["text"] = f"Ejer: {g.ejer.navn}"
                g.lbl["bg"] = g.ejer.farve
                g.lbl["fg"] = "white"
                g.lblPledged["bg"] = "black"
                g.lblPledged["fg"] = "black"
            for g in grunde:                                       # Sælg alle andre grunde til banken
                sp.saelgGrund(g, self.banken, self.banken, 0)
                txt_udgår.insert(tk.END, f"Grunden {g.navn} blev solgt til banken.\n")
                g.lbl["text"] = f"Ejer: {g.ejer.navn}"
                g.lbl["bg"] = g.ejer.farve
                g.lbl["fg"] = "white"
            if sp.konto > 0:
                if sp.skyldigBeløb > 0:               # Overfør hele spillerens kontantbeholdning til kreditor
                    txt_udgår.insert(tk.END, f"{sp.navn} har nu {sp.konto} kr, som overføres til {sp.kreditor.navn}\nfor delvist at dække skyldig beløb på {sp.skyldigBeløb}.\n")
                    sp.betal(sp.kreditor, sp.konto)
                else:
                    txt_udgår.insert(tk.END, f"{sp.navn} har nu {sp.konto} kr, som overføres til {self.banken.navn}\n")
                    sp.betal(self.banken, sp.konto)
            sp.bankerot = True
            self.felter[sp.feltnr].piece_pl[self.aktivSpillerNo]["fg"] = "black" # Fjern udgået spillers brik fra pladen
            self.felter[sp.feltnr].piece_pl[self.aktivSpillerNo]["bg"] = "black" # Fjern udgået spillers brik fra pladen
            sp.rekonstruerer = False
            sp.tilFelt = 0
            sp.feltnr = 0
            # sp.totalAntalHuse = 0
            # sp.totalAntalGrunde = 0
            sp.slag = [0,0]
            self.næsteSpiller(self.toEns)
            if sp.kreditor == self.banken:
                self.saveBank()
            else:
                self.savePlayer(sp.kreditor)
                self.opdaterSpillerData(sp.kreditor)
            sp.kreditor = None
            sp.skyldigBeløb = 0
            sp.formue = 0
            self.opdaterSpillerData(sp)
            self.savePlayer(sp)
            self.saveActivePlayer()
            if self.antalAktiveSpillere() < 2:
                self.spilletErSlut = True
                # BESKED OM AT SPILLET ER SLUT INDSÆTTES I ET ELLER ANDET FELT
            btn_afslut["state"] = "normal"
            pass
        def afslut():
            udgå_window.destroy()
            pass
        if fromOtherWindow:
            sourceWindow.destroy()
        udgå_window = tk.Tk()
        udgå_window.title(f"{sp.navn} udgår af spillet")
        txt_udgår = tk.Text(master=udgå_window)
        txt_udgår.pack()
        if not tvunget:
            btn_ja = Button(master=udgå_window, width=200, bg=sp.farve, fg="white", text="Bekræft", command=startSalg)
            btn_ja.pack(padx=2, pady=2)
            btn_nej = Button(master=udgå_window, width=200, bg="#228B22", fg="white", text="Fortryd", command=afslut)
            btn_nej.pack(padx=2, pady=2)
            txt_udgår.insert("1.0", "Bekræft venligst, at du ønsker at udgå af spillet.\n")
        else:
            btn_ja = Button(master=udgå_window, width=200, bg=sp.farve, fg="white", text="Start Terminering", command=startSalg)
            btn_ja.pack(padx=2, pady=2)
            txt_udgår.insert("1.0", "Du er insolvent og udgår af spillet. Tryk 'Start Terminering'.\n")
        btn_afslut = Button(master=udgå_window, width=200, bg="red", fg="white", text="Afslut", state="disabled", command=afslut)
        btn_afslut.pack(padx=2, pady=2)
        # if not tvunget:
        #     btn_afslut["state"] = "disabled"
        udgå_window.mainloop()
        pass

    def field_menu(self, fn):
        def bygHuse():
            print("Du bygger et hus")
            self.bygHuse(self.aktivSpiller, self.felter[fn], field_window, True)
            pass
        def sælgHuse():
            print("Du sælger huse")
            self.sælgHuse(self.aktivSpiller, self.felter[fn], field_window, True, False)
        def pantsæt():
            print("Vil du virkelig pantsætte denne grund?")
            self.aktivSpiller.pantsaetGrund(self.felter[fn], self.banken)
            self.felter[fn].lblPledged["bg"] = "white"
            self.felter[fn].lblPledged["fg"] = "red"
            self.aktivSpiller.beskedTilSpiller(f"{self.felter[fn].navn} er nu pantsat og du fik {self.felter[fn].pantsaetningsVaerdi} kr ind på kontoen.")
            self.opdaterSpillerData(self.aktivSpiller)
            field_window.destroy()
            pass
        def afpantsæt():
            self.aktivSpiller.afPantsaetGrund(self.felter[fn], self.banken)
            self.felter[fn].lblPledged["bg"] = "black"
            self.felter[fn].lblPledged["fg"] = "black"
            self.aktivSpiller.beskedTilSpiller(f"{self.felter[fn].navn} er nu afpantsat og der blev hævet {self.felter[fn].pantsaetningsVaerdi} kr fra din konto.")
            self.opdaterSpillerData(self.aktivSpiller)
            field_window.destroy()
            pass
        def byt():
            print("Hvad vil du bytte med?")
            self.bytteGrunde(self.aktivSpiller, self.felter[fn], field_window, True)
            pass
        def auktion():
            print("Sæt grunden på auktion?")
            self.auktion(self.felter[fn], "none", False, False)
            pass
        def sælgTilBanken():
            print("Sælges til banken")
            salgsPris = self.felter[fn].ejer.saelgGrund(self.felter[fn], self.banken, self.banken, 0)
            self.felter[fn].lbl["text"] = f"Ejer: {self.felter[fn].ejer.navn}"
            self.felter[fn].lbl["bg"] = self.felter[fn].ejer.farve
            self.felter[fn].lbl["fg"] = "white"
            self.felter[fn].lblPledged["bg"] = "black"
            self.felter[fn].lblPledged["fg"] = "black"
            self.aktivSpiller.beskedTilSpiller(f"Grunden er nu solgt til {self.banken.navn} for {salgsPris} kr.")
            pass
        def lukVindue():
            field_window.destroy()
            pass
        print(f"In field menu. Field number {fn}")
        field_window = tk.Tk()
        field_window.title("Felt Menu")
        frm_field_info = tk.Frame(master=field_window, relief=tk.RAISED, borderwidth=1)
        frm_field_info.rowconfigure([0,1,2,3], minsize=1)
        frm_field_info.columnconfigure([0,1], minsize=1)
        frm_field_info.pack(padx=2, pady=2)
        feltEgenskaber, beskrivelse = self.felter[fn].hentFeltEgenskaber()
        i = 0
        værdi = 0
        for egenskab in feltEgenskaber:
            lbl_egenskab = tk.Label(master=frm_field_info, text=egenskab["nøgle"], anchor="w", width=20, relief=tk.SUNKEN, borderwidth=1)
            lbl_egenskab.grid(row=i, column=0, padx=2, pady=2)
            if isinstance(egenskab["værdi"], int):
                værdi = f"{str('{:,}'.format(egenskab['værdi'])).replace(',','.')}"
            else:
                værdi = egenskab["værdi"]
            lbl_egenskab_data = tk.Label(master=frm_field_info, text=værdi, anchor="e", width=15, relief=tk.SUNKEN, borderwidth=1)
            lbl_egenskab_data.grid(row=i, column=1, padx=2, pady=2)
            i += 1

        if self.felter[fn].feltType in ("Gade", "Bryggeri", "Rederi") and self.felter[fn].ejer == self.aktivSpiller and not self.spilletErSlut:
            if (self.felter[fn].feltType in ("Gade") and self.felter[fn].antalHuse == 0) or self.felter[fn].feltType in ("Bryggeri", "Rederi"):
                if self.felter[fn].pantsat:
                    btn_afpantsæt = Button(master=field_window, width=200, bg=self.felter[fn].farve, fg=self.felter[fn].fontFarve, text="Afpantsæt", command=afpantsæt)
                    btn_afpantsæt.pack(padx=2, pady=2)
                else:
                    btn_pantsæt = Button(master=field_window, width=200, bg=self.felter[fn].farve, fg=self.felter[fn].fontFarve, text="Pantsæt", command=pantsæt)
                    btn_pantsæt.pack(padx=2, pady=2)
                    btn_byt = Button(master=field_window, width=200, bg=self.felter[fn].farve, fg=self.felter[fn].fontFarve, text="Byt", command=byt)
                    btn_byt.pack(padx=2, pady=2)
                btn_auktion = Button(master=field_window, width=200, bg=self.felter[fn].farve, fg=self.felter[fn].fontFarve, text="Auktion", command=auktion)
                btn_auktion.pack(padx=2, pady=2)
                btn_sælgTilBanken = Button(master=field_window, width=200, bg=self.felter[fn].farve, fg=self.felter[fn].fontFarve, text="Sælg til Banken", command=sælgTilBanken)
                btn_sælgTilBanken.pack(padx=2, pady=2)
            if self.felter[fn].feltType in ("Gade") and self.felter[fn].gruppe.ejer == self.aktivSpiller and not self.felter[fn].gruppe.pantsatte():
                maxAntal = len(self.felter[fn].gruppe.deltagere) * 5 - self.felter[fn].gruppe.antalHuse()
                if maxAntal > 0:
                    btn_byghuse = Button(master=field_window, width=200, bg=self.felter[fn].farve, fg=self.felter[fn].fontFarve, text="Byg huse på gruppen", command=bygHuse)
                    btn_byghuse.pack(padx=2, pady=2)
                if self.felter[fn].gruppe.antalHuse() > 0:
                    btn_sælghuse = Button(master=field_window, width=200, bg=self.felter[fn].farve, fg=self.felter[fn].fontFarve, text="Sælg huse fra gruppen", command=sælgHuse)
                    btn_sælghuse.pack(padx=2, pady=2)
        btn_luk = Button(master=field_window, width=200, bg="#DC143C", fg="white", text="Luk vinduet", command=lukVindue)
        btn_luk.pack(padx=2, pady=2)
        txt_question = tk.Text(master=field_window, width=40, height=4)
        txt_question.pack()
        txt_question.insert("1.0", beskrivelse)
        pass
        
    def roll_dice(self):
        if self.aktivSpiller.rekonstruerer:
            print(f"{self.aktivSpiller.navn}, du skal først afvikle din gæld")
            self.rekonstruer(self.aktivSpiller, None, False)
        elif self.spilletErSlut:
            self.aktivSpiller.beskedTilSpiller(f"Spillet er slut!!")
            self.opdaterSpillerData(self.aktivSpiller)
        else:
            # print("Terningerne er kastet. Aktiv spiller navn: %s" %self.spillere[self.aktivSpillerNo].navn)
            self.mRound += 1
            auktion = False
            self.terningKast, self.terningSum, self.toEns = self.rafleBaeger.ryst()
            self.opdaterTerninger(self.terningKast)
            self.aktivSpiller.slag = self.terningKast
            print(f"{self.aktivSpiller.navn}: Terningkast, terningSum: {self.terningSum}, {self.terningKast[0]}, {self.terningKast[1]}")
            if self.aktivSpiller.faengslet:
                self.erFængslet()
            else:
                self.aktivSpiller.tilFelt = (self.aktivSpiller.feltnr + self.terningSum) % len(self.felter)
                destFelt = self.felter[self.aktivSpiller.tilFelt]
                for _ in range(self.terningSum):
                    self.felter[self.aktivSpiller.feltnr].piece_pl[self.aktivSpillerNo]["fg"] = "black"
                    self.felter[self.aktivSpiller.feltnr].piece_pl[self.aktivSpillerNo]["bg"] = "black"
                    self.aktivSpiller.feltnr = (self.aktivSpiller.feltnr + 1) % len(self.felter)
                    self.felter[self.aktivSpiller.feltnr].passerer(self.aktivSpiller, self.banken)
                    self.felter[self.aktivSpiller.feltnr].piece_pl[self.aktivSpillerNo]["fg"] = self.aktivSpiller.farve
                    self.felter[self.aktivSpiller.feltnr].piece_pl[self.aktivSpillerNo]["bg"] = self.aktivSpiller.farve
                    # sleep(5)
                
                print("Main Loop, Du rykker til felt nummer %s, %s" %(self.aktivSpiller.tilFelt+1, destFelt.navn))
                kreditor, skyldigBeloeb, landetStatus = destFelt.landet(self.aktivSpiller, self.terningSum, self.banken)
                self.opdaterSpillerData(self.aktivSpiller)

                if landetStatus == 1:
                    self.vilDukøbe(destFelt, self.aktivSpiller, self.toEns, None, False)
                elif landetStatus in (2, 3):
                    auktion = True
                elif landetStatus == 5:
                    self.gåIFængsel()
                else:
                    print(f"landetStatus: {landetStatus}")
                    self.savePlayer(self.aktivSpiller)

                if destFelt.LaesFeltType() == "Lykken":
                    self.checkProevLykken()
                if self.aktivSpiller.proevLykkenRyk < 0 or self.aktivSpiller.proevLykkenRyk > 0:
                    self.udførPrøvLykkenRyk(None)

                if auktion:
                    self.auktion(destFelt, "none", False, False)

                if skyldigBeloeb > 0:
                    self.udredSkyldigBeløb(skyldigBeloeb, kreditor)

            for sp in self.spillere:
                self.opdaterSpillerData(sp)
            self.næsteSpiller(self.toEns)
            self.saveActivePlayer()
        pass

    def vilDukøbe(self, felt, sp, toEns, sourceWindow, fromOtherWindow):
        def svarJa():
            # felt.aendreEjer(sp)
            sp.koebGrund(felt, self.banken)
            felt.gruppe.opdaterGruppe(sp)
            felt.lbl["text"] = f"Ejer: {felt.ejer.navn}"
            felt.lbl["bg"] = felt.ejer.farve
            felt.lbl["fg"] = "white"
            self.næsteSpiller(toEns)
            for spiller in self.spillere:
                self.opdaterSpillerData(spiller)
            self.savePlayer(sp)
            self.saveField(felt)
            self.saveGroup(felt.gruppe)
            self.saveBank()
            self.saveActivePlayer()
            answer_window.destroy()
            pass
        def svarNej():
            self.auktion(felt, answer_window, True, False)
            # self.næsteSpiller(toEns)
            # answer_window.destroy()
            pass
        if fromOtherWindow:
            sourceWindow.destroy()
        answer_window = tk.Tk()
        answer_window.title(f"{sp.navn}, svar venligst")
        txt_question = tk.Text(master=answer_window)
        txt_question.pack()
        txt_question.insert("1.0", sp.besked)
        btn_ja = Button(master=answer_window, width=200, bg=sp.farve, fg="white", text="Ja", command=svarJa)
        btn_ja.pack(padx=2, pady=2)
        btn_nej = Button(master=answer_window, width=200, bg="red", fg="white", text="Nej", command=svarNej)
        btn_nej.pack(padx=2, pady=2)
        answer_window.mainloop()
        pass

    def gåIFængsel(self):
        def gørDetFærdigt():
            kreditor = self.banken
            auktion = False
            skyldigBeløb = 0
            if self.aktivSpiller.proevLykkenRyk < 0 or self.aktivSpiller.proevLykkenRyk > 0:
                kreditor, skyldigBeløb, auktion = self.udførPrøvLykkenRyk(gif_window)
            if skyldigBeløb > 0:
                self.udredSkyldigBeløb(skyldigBeløb=skyldigBeløb, kreditor=kreditor)
            if auktion:
                pass
                self.auktion(self.felter[self.aktivSpiller.tilFelt], gif_window, True, False)
            self.næsteSpiller(self.toEns)
            for sp in self.spillere:
                self.opdaterSpillerData(sp)
            self.savePlayer(self.aktivSpiller)
            self.saveActivePlayer()
            gif_window.destroy()
            pass
        gif_window = tk.Tk()
        gif_window.title("Gå i fængsel")
        txt_pl = tk.Text(master=gif_window)
        txt_pl.pack()
        plTekst = f"{self.aktivSpiller.navn} trak dette kort:\nDu fængsles og skal rykke til fængslet. Du får ikke startpenge."
        txt_pl.insert("1.0", plTekst)
        btn_ok = Button(master=gif_window, width=200, bg="blue", fg="white", text="Pokkers!!", command=gørDetFærdigt)
        btn_ok.pack(padx=2, pady=2)
        gif_window.mainloop()
        pass

    def erFængslet(self):
        def løslad():
            self.felter[self.aktivSpiller.feltnr].loeslades(self.aktivSpiller)
            afslut()
            pass
        def løsladModKaution():
            self.felter[self.aktivSpiller.feltnr].løsladModKaution(self.aktivSpiller, self.banken)
            afslut()
            pass
        def benådning():
            self.felter[self.aktivSpiller.feltnr].benådning(self.aktivSpiller)
            afslut()
            pass
        def forblivFængslet():
            self.felter[self.aktivSpiller.feltnr].forblivFængslet(self.aktivSpiller)
            afslut()
            pass
        def afslut():
            self.næsteSpiller(self.toEns)
            for spiller in self.spillere:
                self.opdaterSpillerData(spiller)
            self.savePlayer(self.aktivSpiller)
            self.saveActivePlayer()
            gif_window.destroy()
            pass
        print("***** Du er i fængsel *****")
        gif_window = tk.Tk()
        gif_window.title(f"{self.aktivSpiller.navn}, du er i fængsel")
        txt_pl = tk.Text(master=gif_window)
        txt_pl.pack()
        if self.toEns:
            fTekst = f"... men du slog to ens, så du løslades og kan gå videre i næste runde."
            btn_toens = Button(master=gif_window, width=200, bg=self.aktivSpiller.farve, fg="white", text="Juhuu!!", command=løslad)
            btn_toens.pack(padx=2, pady=2)
        elif self.aktivSpiller.antalRunderIFaengsel > 2:
            fTekst = f"Du slog ikke to ens.\nDu har siddet i fængsel i {self.aktivSpiller.antalRunderIFaengsel} runder, så nu skal du betale kaution, som er {self.felter[self.aktivSpiller.feltnr].kaution} kr."
            btn_maxrunder = Button(master=gif_window, width=200, bg=self.aktivSpiller.farve, fg="white", text="Nå", command=løsladModKaution)
            btn_maxrunder.pack(padx=2, pady=2)
        else:
            fTekst = f"Du slog ikke to ens.\nDu kan vælge mellem følgende muligheder:"
            btn_kaution = Button(master=gif_window, width=200, bg="#663399", fg="white", text=f"Betal kaution, kr. {self.felter[self.aktivSpiller.feltnr].kaution}", command=løsladModKaution)
            btn_kaution.pack(padx=2, pady=2)
            if self.aktivSpiller.antalBenaadningsKort > 0:
                btn_benådning = Button(master=gif_window, width=200, bg="#8B0000", fg="white", text=f"Brug et benådningskort", command=benådning)
                btn_benådning.pack(padx=2, pady=2)
            btn_bliv = Button(master=gif_window, width=200, bg="#B8860B", fg="white", text=f"Bliv i fængsel", command=forblivFængslet)
            btn_bliv.pack(padx=2, pady=2)
        txt_pl.insert("1.0", fTekst)
        gif_window.mainloop()
        pass

    def næsteSpiller(self, toEns):
        if self.aktivSpiller.rekonstruerer:
            print(f"{self.aktivSpiller.navn} mangler at betale nogen penge")
        elif toEns and self.aktivSpiller.antalToEns < 3 and not self.aktivSpiller.erLigeKommetUd and not self.aktivSpiller.bankerot:
            print("Du slog to ens, så det er din tur igen")
            self.aktivSpiller.antalToEns += 1
        else:
            # print("Slog ikke to ens. Aktiv Spiller nummer %s." %self.aktivSpillerNo)
            if self.aktivSpiller.antalToEns > 2:
                self.aktivSpiller.beskedTilSpiller(f"Du har slået to ens {self.aktivSpiller.antalToEns} gange, så du må ikke slå igen.")
                self.opdaterSpillerData(self.aktivSpiller)
            self.aktivSpiller.erLigeKommetUd = False
            self.aktivSpiller.antalToEns = 0
            self.aktivSpillerNo = (self.aktivSpillerNo + 1) % self.antalSpillere
            self.aktivSpiller = self.spillere[self.aktivSpillerNo]
            # print("Aktiv Spiller nummer %s." %self.aktivSpillerNo)
            print("Aktiv spiller navn: %s" %self.spillere[self.aktivSpillerNo].navn)
            while self.aktivSpiller.bankerot:
                self.aktivSpillerNo = (self.aktivSpillerNo + 1) % self.antalSpillere
                # print("Han var bankerot. Aktiv Spiller nummer %s." %self.aktivSpillerNo)
                print("Han var bankerot. Aktiv spiller navn: %s" %self.spillere[self.aktivSpillerNo].navn)
                self.aktivSpiller = self.spillere[self.aktivSpillerNo]
        self.lblCurrentPlayer["text"] = self.aktivSpiller.navn
        self.lblCurrentPlayer["bg"] = self.aktivSpiller.farve
        pass

    def checkProevLykken(self):
        def gørDetFærdigt():
            self.antalOK += 1
            if self.antalOK < 2:
                kreditor = self.banken
                auktion = False
                skyldigBeløb = skyldigBeløb1
                if self.aktivSpiller.proevLykkenRyk < 0 or self.aktivSpiller.proevLykkenRyk > 0:
                    if self.aktivSpiller.prøvLykkenType == 4 and self.felter[self.aktivSpiller.tilFelt].feltType == "Rederi":
                        self.felter[self.aktivSpiller.tilFelt].dobbeltLeje = True
                        print(f"{self.aktivSpiller.navn} skal betale dobbeltleje på {self.felter[self.aktivSpiller.tilFelt].navn}")
                    kreditor, skyldigBeløb, auktion = self.udførPrøvLykkenRyk(pl_window)
                if skyldigBeløb > 0:
                    self.udredSkyldigBeløb(skyldigBeløb=skyldigBeløb, kreditor=kreditor)
                if auktion:
                    self.auktion(self.felter[self.aktivSpiller.tilFelt], pl_window, True, False)
                self.savePlayer(self.aktivSpiller)
                self.næsteSpiller(self.toEns)
                for sp in self.spillere:
                    self.opdaterSpillerData(sp)
                self.saveBank()
                self.saveActivePlayer()
            pl_window.destroy()
            pass
        self.antalOK = 0
        proevLykkenKort = self.proevLykkenStak.pop()
        skyldigBeløb1 = proevLykkenKort.eksekver(self.aktivSpiller, self.banken)
        self.proevLykkenStak.insert(0, proevLykkenKort)
        if self.aktivSpiller.TilAlleDeAndre:
            self.delUd(self.aktivSpiller, proevLykkenKort)
        if self.aktivSpiller.modtagFraDeAndre:
            self.modtagFraAndreSpillere(self.aktivSpiller, proevLykkenKort)
        pl_window = tk.Tk()
        pl_window.title("Prøv Lykken Kort")
        txt_pl = tk.Text(master=pl_window)
        txt_pl.pack()
        plTekst = f"{self.aktivSpiller.navn} trak dette kort:\n{proevLykkenKort.laesTekst()}\n\n{self.aktivSpiller.besked}"
        txt_pl.insert("1.0", plTekst)
        btn_ok = Button(master=pl_window, width=200, bg="blue", fg="white", text="OK", command=gørDetFærdigt)
        btn_ok.pack(padx=2, pady=2)
        pl_window.mainloop()
        pass
        
    def delUd(self, giver, PLKort):
        for sp in self.spillere:
            if sp != giver:
                giver.betal(sp, PLKort.beloeb)
                t = "%s modtog %s kr fra %s." %(sp.navn, PLKort.beloeb, giver.navn)
                print(t)
                sp.beskedTilSpiller(t)
        self.aktivSpiller.TilAlleDeAndre = False
        pass

    def modtagFraAndreSpillere(self, modtager, PLKort):
        for sp in self.spillere:
            if sp != modtager:
                sp.betal(modtager, PLKort.beloeb)
                t = "%s modtog %s kr fra %s." %(modtager.navn, PLKort.beloeb, sp.navn)
                print(t)
                sp.beskedTilSpiller(t)
        self.aktivSpiller.modtagFraDeAndre = False
        pass

    def udførPrøvLykkenRyk(self, sourceWindow):
        kreditor = self.banken
        skyldigBeloeb = 0
        auktion = False
        while self.aktivSpiller.proevLykkenRyk < 0 or self.aktivSpiller.proevLykkenRyk > 0:
            destFelt = self.felter[self.aktivSpiller.tilFelt]
            while self.aktivSpiller.feltnr != self.aktivSpiller.tilFelt:
                self.felter[self.aktivSpiller.feltnr].piece_pl[self.aktivSpillerNo]["fg"] = "black"
                self.felter[self.aktivSpiller.feltnr].piece_pl[self.aktivSpillerNo]["bg"] = "black"
                self.aktivSpiller.feltnr = (self.aktivSpiller.feltnr + self.aktivSpiller.proevLykkenRyk) % len(self.felter) # proevLykkenRyk kan være 1 eller -1, afhængig af, om spilleren skal rykke frem eller tilbage.
                self.felter[self.aktivSpiller.feltnr].passerer(self.aktivSpiller, self.banken)
                self.felter[self.aktivSpiller.feltnr].piece_pl[self.aktivSpillerNo]["fg"] = self.aktivSpiller.farve
                self.felter[self.aktivSpiller.feltnr].piece_pl[self.aktivSpillerNo]["bg"] = self.aktivSpiller.farve
            self.aktivSpiller.proevLykkenRyk = 0
            kreditor, skyldigBeloeb, landetStatus = self.felter[self.aktivSpiller.feltnr].landet(self.aktivSpiller, self.terningSum, self.banken)
            self.aktivSpiller.faarStartPenge = True
            if landetStatus == 1:
                self.vilDukøbe(destFelt, self.aktivSpiller, self.toEns, sourceWindow, True)
            elif landetStatus in (2, 3):
                auktion = True
            elif landetStatus == 5:
                self.gåIFængsel()
            else:
                print(f"landetStatus: {landetStatus}")
            if self.felter[self.aktivSpiller.tilFelt].LaesFeltType() == "Lykken":
                self.checkProevLykken()
        return kreditor, skyldigBeloeb, auktion
    
    def udredSkyldigBeløb(self, skyldigBeløb, kreditor):
        if self.aktivSpiller.konto < skyldigBeløb:
            self.aktivSpiller.skyldigBeløb = skyldigBeløb
            self.aktivSpiller.kreditor = kreditor
            t = "Du har ikke nok på din konto til at betale det skyldige beløb."
            print(t)
            self.aktivSpiller.beskedTilSpiller(t)
            self.aktivSpiller.rekonstruerer = True
            self.rekonstruer(self.aktivSpiller, None, False)
        else:
            self.aktivSpiller.betal(kreditor, skyldigBeløb)
            print("Din konto efter betaling af det skyldige beløb: %s." %(self.aktivSpiller.konto))
            self.savePlayer(self.aktivSpiller)
            if kreditor != self.banken:
                self.savePlayer(kreditor)
            else:
                self.saveBank()
            self.saveActivePlayer()
        pass

    def findGruppeTilGrundByt(self, sp):
        def spEjerEn(sp, gruppe):
            for deltager in gruppe.deltagere:
                if deltager.ejer == sp:
                    return True
        grupperEjerTo = []
        grupperEjerEn = []
        matchTo = False
        matchEn = False
        matchToTilEn = False
        matchEnTilEn = False
        print("- - - - - - - - - - - - - - - - - - - - - - - - - - - - -")
        print("Finder grupper, hvor alle grunde er solgt, og du ejer to grunde ud af tre...")
        for gruppe in self.grupper:
            if gruppe.ejer == self.banken and gruppe.alleSolgt and gruppe.ejerAfTo == sp:
                print("Har fundet gruppe %s. %s ejer den tredje." %(gruppe.navn, gruppe.ejerAfEn.navn))
                grupperEjerTo.append(gruppe)
                matchTo = True
            elif spEjerEn(sp, gruppe) and gruppe.alleSolgt and gruppe.ejer == self.banken:
                print("Du ejer en i %s, hvor alle solgt" %gruppe.navn)
                grupperEjerEn.append(gruppe)
                matchEn = True
        if matchTo:
            print("Undersøger hvad ejeren af den tredje kan tilbyde...")
            for gruppeEjerTo in grupperEjerTo:
                print("Forsøger at finde en gruppe, hvor %s har to og du har en" %gruppeEjerTo.ejerAfEn.navn)
                for deltager in gruppeEjerTo.deltagere:
                    if deltager.ejer == gruppeEjerTo.ejerAfEn:
                        grund1 = deltager # grund1 ejes af den anden spiller
                for gruppe in self.grupper:
                    if not matchToTilEn:
                        if gruppe.ejer == self.banken and gruppe.alleSolgt and gruppe.ejerAfTo == gruppeEjerTo.ejerAfEn and gruppe.ejerAfEn == sp:
                            print("Fantastisk match. %s: Du ejer to grunde og %s ejer en. %s: %s ejer to grunde og du ejer en" %(gruppeEjerTo.navn, gruppeEjerTo.ejerAfEn.navn, gruppe.navn, gruppe.ejerAfTo.navn))
                            matchToTilEn = True
                            for deltager in gruppe.deltagere:
                                if deltager.ejer == self.aktivSpiller:
                                    grund2 = deltager # grund2 ejes af den aktive spiller
                            # self.udfoerGrundByt(self.aktivSpiller, grund1, gruppeEjerTo.ejerAfEn, grund2)
                            return True, grund1, gruppeEjerTo.ejerAfEn, grund2
                if not matchToTilEn and matchEn:
                    print("Fandt ikke en anden gruppe, hvor %s har to og du har en" %gruppeEjerTo.ejerAfEn.navn)
                    Success = False
                    for gruppeEjerEn in grupperEjerEn:
                        print("Undersøger %s, hvor du ejer en" %gruppeEjerEn.navn)
                        andenEjersGrundFundet = False
                        foersteEjersGrundFundet = False
                        if not Success:
                            for deltager in gruppeEjerEn.deltagere:
                                if deltager.ejer == gruppeEjerTo.ejerAfEn:
                                    andenEjersGrundFundet = True
                                    print("Har fundet en grund i %s, %s, som %s ejer" %(gruppeEjerEn.navn, deltager.navn, deltager.ejer.navn))
                                if deltager.ejer == sp:
                                    grund2 = deltager # grund2 ejes af den aktive spiller
                                    foersteEjersGrundFundet = True
                            if andenEjersGrundFundet and foersteEjersGrundFundet:
                                print("Har fundet %s, som ejes af %s, og %s, som ejes af %s" %(grund1.navn, grund1.ejer.navn, grund2.navn, grund2.ejer.navn))
                                Success = True
                    if Success:
                        # self.udfoerGrundByt(self.aktivSpiller, grund1, gruppeEjerTo.ejerAfEn, grund2)
                        return True, grund1, gruppeEjerTo.ejerAfEn, grund2
                        
        if matchEn:
            print("Du har ikke to i nogen grupper. Undersøger, om du kan bytte i en gruppe, hvor alle er solgt og du ejer en.")
            for gruppeEjerEn in grupperEjerEn:
                print("Starter med at undersøge %s, hvor alle er solgt, og du ejer en" %gruppeEjerEn.navn)
                potentielleGrunde = []
                Success = False
                for deltager in gruppeEjerEn.deltagere:
                    if deltager.ejer == sp:
                        spEjer = deltager
                        print("Det er %s" %spEjer.navn)
                    else:
                        potentielleGrunde.append(deltager)
                for gruppe in self.grupper:
                    if not matchEnTilEn and not gruppe == gruppeEjerEn and not gruppe.ejer == sp:
                        fundetPotentielGruppe = False
                        fundetPotentielBytteGrund = False
                        print("Måske et match i %s?" %gruppe.navn)
                        for deltager in gruppe.deltagere:
                            if deltager.ejer == sp:
                                fundetPotentielGruppe = True
                                print("Du ejer i hvert fald %s" %deltager.navn)
                                grund2 = deltager
                            else:
                                for pot in potentielleGrunde:
                                    if pot.ejer == deltager.ejer and not fundetPotentielBytteGrund:
                                        fundetPotentielBytteGrund = True
                                        grund1 = pot # grund1 ejes af den anden spiller
                                        print("%s ejes af %s, som også ejer %s i gruppe %s" %(deltager.navn, deltager.ejer.navn, pot.navn, gruppeEjerEn.navn))
                            if fundetPotentielGruppe and fundetPotentielBytteGrund:
                                Success = True
                                matchEnTilEn = True
                                # self.udfoerGrundByt(sp, grund1, grund1.ejer, grund2)
                                return True, grund1, grund1.ejer, grund2
                            else:
                                return False, self.felter[0], self.banken, self.felter[0]  # Kan ikke returnere 'None', så, returnerer tilfældige grunde
        else:
            return False, self.felter[0], self.banken, self.felter[0]  # Kan ikke returnere 'None', så, returnerer tilfældige grunde
        print("Så kan jeg ikke gøre mere i denne omgang")
        pass

    def bytteAnalyse(self):
        def accepterBytte():
            self.udfoerGrundByt(self.aktivSpiller, grund1, g1ejer, grund2)
            bytte_window.destroy()
            pass
        def afvisBytte():
            bytte_window.destroy()
            pass

        lukkeTekst = "Fortryd"
        bytteMulighed, grund1, g1ejer, grund2 = self.findGruppeTilGrundByt(self.aktivSpiller)
        if bytteMulighed:
            bytteTekst = f"{self.aktivSpiller.navn} vil bytte {grund2.navn}, pris {grund2.pris}, med {grund1.navn}, pris {grund1.pris}, som ejes af {g1ejer.navn}.\n"
            if grund2.pris > grund1.pris:
                bytteTekst += f"Prisforskellen er {grund2.pris-grund1.pris}, som {g1ejer.navn} skal betale til {self.aktivSpiller.navn}.\n"
            else:
                bytteTekst += f"Prisforskellen er {grund1.pris-grund2.pris}, som {self.aktivSpiller.navn} skal betale til {g1ejer.navn}.\n"
            bytteTekst += f"Accepterer I begge dette bytte og at betale prisforskellen?\n"
        else:
            bytteTekst = f"Der er ikke nogen oplagte bytte muligheder."
            lukkeTekst = "Luk"

        bytte_window = tk.Tk()
        bytte_window.title("Bytte Analyse")
        txt_rekon = tk.Text(master=bytte_window)
        txt_rekon.pack()
        txt_rekon.insert("1.0", bytteTekst)
        if bytteMulighed:
            btn_send = Button(master=bytte_window, width=200, bg="blue", fg="white", text="Accepter", command=accepterBytte)
            btn_send.pack(padx=2, pady=2)
        btn_fortryd = Button(master=bytte_window, width=200, bg="red", fg="white", text=lukkeTekst, command=afvisBytte)
        btn_fortryd.pack(padx=2, pady=2)
        bytte_window.mainloop()
        pass

    def bytteGrunde(self, sp, felt, sourceWindow, fromOtherWindow):
        def accepterBytte():
            self.udfoerGrundByt(self.aktivSpiller, self.bytteKandidat, self.bytteKandidat.ejer, felt)
            bytte_window.destroy()
            pass
        def mitBytte():
            fundet = False
            if ent_grund.get().isnumeric():
                grundnr = int(ent_grund.get())
                if grundnr >= 1 and grundnr <= len(self.felter):
                    kandidat = self.felter[grundnr]
                    fundet = True
                else:
                    txt_bytte.insert(tk.END, f"Det var et ugyldigt nummer, prøv igen.\n")
                    ent_grund.delete(0, tk.END)
            else:
                grund_str = ent_grund.get()
                if len(grund_str) > 1:
                    potentielle = []
                    søge_længder = [2, 5, 1000]
                    l = len(søge_længder)
                    print(f"Antal søgelængder: {l}")
                    i = 0
                    fortsæt = True
                    while not fundet and fortsæt and i < l:
                        sl = søge_længder[i]
                        if len(grund_str) >= sl:
                            if sl > len(grund_str):
                                sl = len(grund_str)
                            for g in self.felter:
                                if grund_str[:sl] == g.navn[:sl]:
                                    potentielle.append(g)
                                    print(f"Fandt en potentiel grund: {g.navn}")
                            if len(potentielle) == 1:
                                fundet = True
                                fortsæt = False
                                kandidat = potentielle[0]
                                txt_bytte.insert(tk.END, f"Har fundet '{potentielle[0].navn}'.\n")
                            elif len(potentielle) == 0:
                                txt_bytte.insert(tk.END, f"Ingen grunde matcher '{grund_str}'. Prøv igen.\n")
                                fortsæt = False
                            else:
                                i += 1
                        else:
                            txt_bytte.insert(tk.END, f"Flere end en grund matcher '{grund_str}'. Prøv igen.\n")
                else:
                    txt_bytte.insert(tk.END, f"Du skal indtaste mere end en karakter. Prøv igen.\n")
                    ent_grund.delete(0, tk.END)
            if fundet:
                if kandidat.feltType in ("Gade", "Rederi", "Bryggeri"):
                    if kandidat.ejer == self.banken:
                        txt_bytte.insert(tk.END, f"Banken ejer denne grund, så du kan ikke bytte med den. Prøv igen.\n")
                        ent_grund.delete(0, tk.END)
                    elif kandidat.ejer == sp:
                        txt_bytte.insert(tk.END, f"Du ejer selv denne grund. Prøv igen.\n")
                        ent_grund.delete(0, tk.END)
                    else:
                        if kandidat.feltType == "Gade" and kandidat.antalHuse >0:
                            txt_bytte.insert(tk.END, f"Der er huse på, så du kan ikke bytte med den. Prøv igen.\n")
                            ent_grund.delete(0, tk.END)
                            pass
                        else:
                            txt_bytte.insert(tk.END, f"{self.aktivSpiller.navn} vil bytte {felt.navn}, pris {felt.pris}, med {kandidat.navn}, pris {kandidat.pris}, som ejes af {kandidat.ejer.navn}.\n")
                            if felt.pris > kandidat.pris:
                                txt_bytte.insert(tk.END, f"Prisforskellen er {felt.pris-kandidat.pris}, som {kandidat.ejer.navn} skal betale til {self.aktivSpiller.navn}.\n")
                            else:
                                txt_bytte.insert(tk.END, f"Prisforskellen er {kandidat.pris-felt.pris}, som {self.aktivSpiller.navn} skal betale til {kandidat.ejer.navn}.\n")
                            txt_bytte.insert(tk.END, f"Accepterer I begge dette bytte og at betale prisforskellen?\n")
                            self.bytteKandidat = kandidat
                            btn_accept["state"] = "normal"
                            btn_send["state"] = "disabled"
                            ent_grund.delete(0, tk.END)
            pass
        def fortryd():
            bytte_window.destroy()
            pass

        if fromOtherWindow:
            sourceWindow.destroy()

        bytte_window = tk.Tk()
        bytte_window.title("Bytte Grunde")
        txt_bytte = tk.Text(master=bytte_window)
        txt_bytte.pack()
        bytteTekst = f"Hvilken grund vil du gerne bytte med? Indtast et navn eller et nummer.\n"
        txt_bytte.insert("1.0", bytteTekst)
        frm_huse = tk.Frame(master=bytte_window, relief=tk.RAISED, borderwidth=1)
        frm_huse.rowconfigure(0, minsize=1)
        frm_huse.columnconfigure([0, 1], minsize=1)
        frm_huse.pack(padx=2, pady=2)
        lbl_bytte = tk.Label(master=frm_huse, text=f"Grund:", width=15, bg="black", fg="white")
        lbl_bytte.grid(row=0, column=0, padx=2, pady=2)
        ent_grund = tk.Entry(master=frm_huse, width=25)
        ent_grund.grid(row=0, column=1, padx=2, pady=2)
        btn_send = Button(master=bytte_window, width=200, bg="blue", fg="white", text="Send", command=mitBytte)
        btn_send.pack(padx=2, pady=2)
        btn_accept = Button(master=bytte_window, width=200, bg="blue", fg="white", text="Accepter bytte", command=accepterBytte)
        btn_accept.pack(padx=2, pady=2)
        btn_accept["state"] = "disabled"
        btn_fortryd = Button(master=bytte_window, width=200, bg="red", fg="white", text="Fortryd", command=fortryd)
        btn_fortryd.pack(padx=2, pady=2)
        bytte_window.mainloop()
        pass

    def udfoerGrundByt(self, sp1, grund1, sp2, grund2):
        if grund2.pris > grund1.pris:
            print("Prisforskellen er %s, som %s skal betale til %s" %(grund2.pris-grund1.pris, sp2.navn, sp1.navn))
            sp1.beskedTilSpiller(f"Du har byttet {grund2.navn} med {grund1.navn}. Prisforskellen er {grund2.pris-grund1.pris}, som du har modtaget fra {sp2.navn}")
            sp2.beskedTilSpiller(f"Du har byttet {grund1.navn} med {grund2.navn}. Prisforskellen er {grund2.pris-grund1.pris}, som du har betalt til {sp1.navn}")
            sp2.betal(sp1, grund2.pris-grund1.pris)
        else:
            print("Prisforskellen er %s, som %s skal betale til %s" %(grund1.pris-grund2.pris, sp1.navn, sp2.navn))
            sp1.beskedTilSpiller(f"Du har byttet {grund2.navn} med {grund1.navn}. Prisforskellen er {grund1.pris-grund2.pris}, som du har betalt til {sp2.navn}")
            sp2.beskedTilSpiller(f"Du har byttet {grund1.navn} med {grund2.navn}. Prisforskellen er {grund1.pris-grund2.pris}, som du har modtaget fra {sp1.navn}")
            sp1.betal(sp2, grund1.pris-grund2.pris)
        grund2.aendreEjer(sp2)
        grund2.gruppe.opdaterGruppe(sp2)
        grund1.aendreEjer(sp1)
        grund1.gruppe.opdaterGruppe(sp1)
        grund2.lbl["text"] = f"Ejer: {grund2.ejer.navn}"
        grund2.lbl["bg"] = grund2.ejer.farve
        grund2.lbl["fg"] = "white"
        grund1.lbl["text"] = f"Ejer: {grund1.ejer.navn}"
        grund1.lbl["bg"] = grund1.ejer.farve
        grund1.lbl["fg"] = "white"
        self.opdaterSpillerData(grund1.ejer)
        self.opdaterSpillerData(grund2.ejer)
        self.savePlayer(sp1)
        self.savePlayer(sp2)
        self.saveField(grund1)
        self.saveField(grund2)
        self.saveGroup(grund1.gruppe)
        self.saveGroup(grund2.gruppe)
        pass

    def bygHuse(self, sp, felt, sourceWindow, fromOtherWindow):
        def bygHuseIGruppe():
            if ent_antal.get().isnumeric():
                antal = int(ent_antal.get())
                if antal >= 1 and antal <= maxByg:
                    gruppe.bygHuse(sp, antal, self.banken)
                    self.opdaterSpillerData(sp)
                    self.savePlayer(sp)
                    self.saveGroup(felt.gruppe)
                    self.saveBank()
                    for deltager in gruppe.deltagere:
                        self.saveField(deltager)
                        deltager.lblHouses["text"] = f"{deltager.antalHuse}"
                        if deltager.antalHuse > 0:
                            deltager.lblHouses["bg"] = deltager.farve
                            deltager.lblHouses["fg"] = deltager.fontFarve
                    byghuse_window.destroy()
                else:
                    txt_byghuse.insert(tk.END, f"Det var et ugyldigt antal, prøv igen.\n")
                    ent_antal.delete(0, tk.END)
            else:
                txt_byghuse.insert(tk.END, f"Du må kun indtaste et helt tal. Prøv igen.\n")
                ent_antal.delete(0, tk.END)
            pass
        def fortryd():
            byghuse_window.destroy()
            pass
        if fromOtherWindow:
            sourceWindow.destroy()
        gruppe = felt.gruppe
        maxAntal = len(gruppe.deltagere) * 5 - gruppe.antalHuse()
        harRådTil = math.floor(sp.konto / felt.husPris)
        maxByg = min(maxAntal, harRådTil)
        
        byghuse_window = tk.Tk()
        byghuse_window.title("Byg huse på gruppen")
        txt_byghuse = tk.Text(master=byghuse_window)
        txt_byghuse.pack()
        bygHuseTekst = ""
        if harRådTil < maxAntal:
            bygHuseTekst += f"Du har har råd til {maxByg} huse.\n"
        bygHuseTekst += f"Hvor mange huse vil du bygge i gruppen? Indtast antal mellem 1 og {maxByg}\n"
        bygHuseTekst += f"Prisen per hus er {felt.husPris}\n"
        txt_byghuse.insert("1.0", bygHuseTekst)
        frm_huse = tk.Frame(master=byghuse_window, relief=tk.RAISED, borderwidth=1)
        frm_huse.rowconfigure(0, minsize=1)
        frm_huse.columnconfigure([0, 1], minsize=1)
        frm_huse.pack(padx=2, pady=2)
        lbl_huse = tk.Label(master=frm_huse, text=f"Antal huse (1 - {maxByg}):", width=15, bg="black", fg="white")
        lbl_huse.grid(row=0, column=0, padx=2, pady=2)
        ent_antal = tk.Entry(master=frm_huse, width=6)
        ent_antal.grid(row=0, column=1, padx=2, pady=2)
        btn_send = Button(master=frm_huse, width=150, height=20, borderless=1, bg="blue", fg="white", text="Send", command=bygHuseIGruppe)
        btn_send.grid(row=0, column=2, padx=2, pady=2)
        btn_fortryd = Button(master=byghuse_window, width=200, height=20, bg="red", fg="white", text="Fortryd", command=fortryd)
        btn_fortryd.pack(padx=2, pady=2)
        byghuse_window.mainloop()
        pass

    def sælgHuse(self, sp, felt, sourceWindow, fromOtherWindow, fromReconstruction):
        def sælgHuseIGruppe():
            if ent_antal.get().isnumeric():
                antal = int(ent_antal.get())
                if antal >= 1 and antal <= maxAntal:
                    gruppe.sælgHuse(sp, antal, self.banken)
                    self.opdaterSpillerData(sp)
                    self.savePlayer(sp)
                    self.saveField(felt)
                    self.saveGroup(felt.gruppe)
                    self.saveBank()
                    self.saveActivePlayer()
                    for deltager in gruppe.deltagere:
                        deltager.lblHouses["text"] = f"{deltager.antalHuse}"
                        if deltager.antalHuse > 0:
                            deltager.lblHouses["bg"] = deltager.farve
                            deltager.lblHouses["fg"] = deltager.fontFarve
                        else:
                            deltager.lblHouses["bg"] = "black"
                            deltager.lblHouses["fg"] = "black"
                    if fromReconstruction:
                        self.rekonstruer(sp=sp, sourceWindow=byghuse_window, fromOtherWindow=True)
                    else:
                        byghuse_window.destroy()
                else:
                    txt_byghuse.insert(tk.END, f"Det var et ugyldigt antal, prøv igen.\n")
                    ent_antal.delete(0, tk.END)
            else:
                txt_byghuse.insert(tk.END, f"Du må kun indtaste et helt tal. Prøv igen.\n")
                ent_antal.delete(0, tk.END)
            pass
        def fortryd():
            if fromReconstruction:
                self.rekonstruer(sp=sp, sourceWindow=byghuse_window, fromOtherWindow=True)
            else:
                byghuse_window.destroy()
            pass
        if fromOtherWindow:
            sourceWindow.destroy()
        gruppe = felt.gruppe
        maxAntal = gruppe.antalHuse()
        
        byghuse_window = tk.Tk()
        byghuse_window.title("Sælg huse fra gruppen")
        txt_byghuse = tk.Text(master=byghuse_window)
        txt_byghuse.pack()
        bygHuseTekst = f"Hvor mange huse vil du sælge fra gruppen? Indtast antal mellem 1 og {maxAntal}"
        txt_byghuse.insert("1.0", bygHuseTekst)
        frm_huse = tk.Frame(master=byghuse_window, relief=tk.RAISED, borderwidth=1)
        frm_huse.rowconfigure(0, minsize=1)
        frm_huse.columnconfigure([0, 1], minsize=1)
        frm_huse.pack(padx=2, pady=2)
        lbl_huse = tk.Label(master=frm_huse, text=f"Antal huse (1 - {maxAntal}):", width=15, bg="black", fg="white")
        lbl_huse.grid(row=0, column=0, padx=2, pady=2)
        ent_antal = tk.Entry(master=frm_huse, width=6)
        ent_antal.grid(row=0, column=1, padx=2, pady=2)
        btn_send = Button(master=frm_huse, width=150, height=20, borderless=1, bg="blue", fg="white", text="Send", command=sælgHuseIGruppe)
        btn_send.grid(row=0, column=2, padx=2, pady=2)
        # btn_send = Button(master=byghuse_window, width=200, bg="blue", fg="white", text="Send", command=sælgHuseIGruppe)
        # btn_send.pack(padx=2, pady=2)
        btn_fortryd = Button(master=byghuse_window, width=200, bg="red", fg="white", text="Fortryd", command=fortryd)
        btn_fortryd.pack(padx=2, pady=2)
        byghuse_window.mainloop()
        pass

    def auktion(self, grund, sourceWindow, fromOtherWindow, fromReconstruction):
        def budGivet():
            if not self.ingenBydere:
                if ent_bid.get().isnumeric():
                    bud = int(ent_bid.get())
                    if bud > self.salgsPris and bud < self.byder.konto:
                        self.salgsPris = bud
                        self.byder.sidsteBud = self.salgsPris
                        self.byder.harBudt = True
                        print(f"Bedste bud nu: {bud}")
                        l = len(self.potentielleBydere)
                        if l == 1:
                            print(f"Der var kun en byder. Fik grunden")
                            grundHandel()
                        elif l-1 == self.byderNummer:
                            print(f"Byder var sidst i listen")
                            self.byderNummer = 0
                            nyByder()
                        else:
                            print("Byder er i midten")
                            self.byderNummer += 1
                            nyByder()
                    else:
                        txt_auction.insert(tk.END, f"Det var et ugyldigt bud, prøv igen.\n")
                        ent_bid.delete(0, tk.END)
                else:
                    txt_auction.insert(tk.END, f"Du må kun indtaste et helt tal. Prøv igen.\n")
                    ent_bid.delete(0, tk.END)
            else:
                self.næsteSpiller(self.toEns)
                for spiller in self.spillere:
                    self.opdaterSpillerData(spiller)
                self.saveActivePlayer()
                if fromReconstruction:
                    self.rekonstruer(self.aktivSpiller, auction_window, True)
                else:
                    auction_window.destroy()
            pass
        def byderIkke():
            l = len(self.potentielleBydere)
            if l == 1:
                print(f"Der var kun en byder, nu ingen")
                self.potentielleBydere.pop()
                if grund.ejer != self.banken:
                    sælgTilBanken()
                else:
                    afslut(f"Der er ingen potentielle bydere. Grunden sælges ikke. Tryk venligst på knappen 'Afslut'\n")
                    btn_nobid["state"] = "disabled"
            elif l == 2:
                print(f"Der er nu kun en byder tilbage. Vedkommende får den.")
                self.potentielleBydere.pop(self.byderNummer)
                self.byder = self.potentielleBydere[0]
                self.byderNummer = 0
                if self.byder.harBudt:
                    grundHandel()
                    print(f"{self.byderNavn} får den.")
                else:
                    nyByder()
            elif l-1 == self.byderNummer:
                print(f"Byder var sidst i listen")
                self.potentielleBydere.pop(self.byderNummer)
                self.byderNummer = 0
                nyByder()
            else:
                print("Byder er i midten")
                self.potentielleBydere.pop(self.byderNummer)
                nyByder()
            pass
        def sælgTilBanken():
            sælger = grund.ejer
            grund.ejer.beskedTilSpiller(f"{grund.navn} er solgt til {self.banken.navn} for {self.salgsPris}.")
            salgsPris = grund.ejer.saelgGrund(grund, self.banken, self.banken, 0)
            grund.lbl["text"] = f"Ejer: {grund.ejer.navn}"
            grund.lbl["bg"] = grund.ejer.farve
            grund.lbl["fg"] = "white"
            grund.lblPledged["bg"] = "black"
            grund.lblPledged["fg"] = "black"
            afslut(f"Grunden er nu solgt til {self.banken.navn} for {self.salgsPris} kr. Tryk på knappen 'Afslut'")
            btn_nobid["state"] = "disabled"
            self.savePlayer(sælger)
            self.saveField(grund)
            self.saveGroup(grund.gruppe)
            self.saveBank()
            pass
        def grundHandel():
            sælger = grund.ejer
            sælger.beskedTilSpiller(f"{grund.navn} er solgt til {self.byder.navn} for {self.salgsPris}.")
            salgsPris = grund.ejer.saelgGrund(grund, self.byder, self.banken, self.salgsPris)
            grund.lbl["text"] = f"Ejer: {grund.ejer.navn}"
            grund.lbl["bg"] = grund.ejer.farve
            grund.lbl["fg"] = "white"
            grund.ejer.beskedTilSpiller(f"Du har købt {grund.navn} af {sælger.navn} for {self.salgsPris}.")
            afslut(f"Grunden er nu solgt til {self.byder.navn} for {self.salgsPris} kr. Tryk på knappen 'Afslut'")
            btn_nobid["state"] = "disabled"
            self.savePlayer(sælger)
            self.savePlayer(grund.ejer)
            self.saveField(grund)
            self.saveGroup(grund.gruppe)
            pass
        def afslut(tekst):
            self.ingenBydere = True
            self.byderNavn = "ingen"
            self.btn_text = "Afslut"
            btn_bid["bg"] = "Maroon"
            btn_bid["text"] = self.btn_text
            lbl_bidder["text"] = self.byderNavn
            txt_auction.insert(tk.END, tekst)
            pass
        def nyByder():
            self.byder = self.potentielleBydere[self.byderNummer]
            self.byderNavn = self.byder.navn
            lbl_bidder["text"] = self.byderNavn
            ent_bid.delete(0, tk.END)
            txt_auction.insert(tk.END, f"Der skal bydes mere end {self.salgsPris} kr. Næste potentielle byder er {self.byderNavn}. Vil du byde?\n")
            pass
        # sp = grund.ejer
        if fromOtherWindow:
            sourceWindow.destroy()
        self.salgsPris = grund.returPris - grund.pantsaetningsVaerdi*grund.pantsat
        self.byderNavn = "ingen"
        self.byderNummer = 0
        self.ingenBydere = False
        self.btn_text = "Byd"
        self.btn_nobid_text = "Byder ikke"
        self.potentielleBydere = []
        for potByder in self.spillere:
            if potByder != grund.ejer and potByder != self.aktivSpiller and not potByder.bankerot and potByder.konto > self.salgsPris:
                potByder.harBudt = False
                potByder.sidsteBud = 0
                self.potentielleBydere.append(potByder)
        if len(self.potentielleBydere) > 0:
            self.byder = self.potentielleBydere[0]
            self.byderNavn = self.byder.navn
            self.byderNummer = 0
            print(f"Fundet potentiel køber, der må og kan købe: {self.byderNavn}")
        else:
            self.ingenBydere = True
        auction_window = tk.Tk()
        auction_window.title("Så er der auktion!")
        txt_auction = tk.Text(master=auction_window)
        txt_auction.pack()
        auktionTekst = f"{grund.navn} sælges til højestbydende.\n"
        auktionTekst += f"Nuværende ejer er {grund.ejer.navn}\n"
        if grund.pantsat:
            auktionTekst += f"Grunden er pantsat. Bydere skal byde en pris, der tager højde for, at den skal afpantsættes for {grund.pantsaetningsVaerdi} kr.\n"
        auktionTekst += f"Mindste budpris er {self.salgsPris} kr.\n"
        if self.ingenBydere:
            if grund.ejer == self.banken:
                auktionTekst += f"Der er ingen potentielle bydere, der opfylder kravene. Grunden sælges ikke. Tryk venligst på knappen 'Afslut'\n"
                self.btn_text = "Afslut"
            else:
                # auktionTekst += f"Der er ingen potentielle bydere, der opfylder kravene. Grunden sælges til banken. Tryk venligst på knappen 'Afslut'\n"
                sælgTilBanken()
        else:
            auktionTekst += f"Første potentielle byder er {self.byderNavn}. Vil du byde?\n"
        txt_auction.insert("1.0", auktionTekst)
        frm_bid = tk.Frame(master=auction_window, relief=tk.RAISED, borderwidth=1)
        frm_bid.rowconfigure(0, minsize=1)
        frm_bid.columnconfigure([0, 1], minsize=1)
        frm_bid.pack(padx=2, pady=2)
        btn_bid = Button(master=auction_window, width=200, bg="blue", fg="white", text=self.btn_text, command=budGivet)
        btn_bid.pack(padx=2, pady=2)
        btn_nobid = Button(master=auction_window, width=200, bg="blue", fg="white", text=self.btn_nobid_text, command=byderIkke)
        btn_nobid.pack(padx=2, pady=2)
        lbl_bidder = tk.Label(master=frm_bid, text=f"{self.byderNavn}", width=10, bg="black", fg="white")
        lbl_bidder.grid(row=0, column=0, padx=2, pady=2)
        ent_bid = tk.Entry(master=frm_bid, width=6)
        ent_bid.grid(row=0, column=1, padx=2, pady=2)
        auction_window.mainloop()
        pass

    def checkRekonstruktion(self, sp):
        print(f"Checker rekonstruktion for {sp.navn}. Kreditor er {sp.kreditor.navn}")
        if sp.rekonstruerer:
            if sp.konto > sp.skyldigBeløb:
                sp.betal(sp.kreditor, sp.skyldigBeløb)
                sp.skyldigBeløb = 0
                sp.rekonstruerer = False
                self.næsteSpiller(self.toEns)
                self.savePlayer(sp)
                self.opdaterSpillerData(sp)
                if sp.kreditor == self.banken:
                    self.saveBank()
                else:
                    self.savePlayer(sp.kreditor)
                    self.opdaterSpillerData(sp.kreditor)
                self.saveActivePlayer()
            else:
                print(f"{sp.navn}, du er ikke færdig med at betale din gæld.")
                sp.beskedTilSpiller("Du har stadig ikke penge nok til at betale din gæld.")
                self.opdaterSpillerData(sp)
        else:
            print(f"{sp.navn}, du er nok ikke ved at rekonstruere.")
        pass

    def rekonstruer(self, sp, sourceWindow, fromOtherWindow):
        def pantsæt(g, number):
            if g.pantsat:
                sp.beskedTilSpiller(f"{g.navn} er allerede pantsat!!")
                print(f"{g.navn} er allerede pantsat!!")
            else:
                sp.pantsaetGrund(g, self.banken)
                restBeløb = max(0, sp.skyldigBeløb-sp.konto)
                skafTekst = f"{g.navn} er nu pantsat og du fik {g.pantsaetningsVaerdi} kr ind på kontoen.\n"
                if restBeløb > 0:
                    skafTekst += f"Nu mangler du at skaffe {restBeløb}\n"
                else:
                    skafTekst += f"Nu har du penge nok til at betale det skyldige beløb.\n"
                    skafTekst += f"Tryk 'Afslut' for at betale.\n"
                txt_rekon.insert(tk.END, skafTekst)
                g.lblPledged["bg"] = "white"
                g.lblPledged["fg"] = "red"
                self.aktivSpiller.beskedTilSpiller(f"{g.navn} er nu pantsat og du fik {g.pantsaetningsVaerdi} kr ind på kontoen.")
                self.opdaterSpillerData(self.aktivSpiller)
                lbl_mps[number].destroy()
                btn_mps_send[number].destroy()
                self.savePlayer(sp)
                self.saveField(g)
                self.saveGroup(g.gruppe)
                self.saveBank()
            pass
        def sælgGrund(g, number):
            if g.ejer == sp:
                self.auktion(g, skaf_window, True, True)
            else:
                print(f"{sp.navn} ejer ikke {g.navn}")
            pass
        def sælgHuse(g, number):
            if g.ejer == sp:
                self.sælgHuse(self.aktivSpiller, g, skaf_window, True, True)
            else:
                print(f"{sp.navn} ejer ikke {g.navn}")
            pass
        def afslut():
            if udgår:
                self.udgå(sp, True, skaf_window, True)
            else:
                self.checkRekonstruktion(sp)
            skaf_window.destroy()
            pass
        
        print(f"Er startet på at skaffe penge. Der skal skaffes {sp.skyldigBeløb - sp.konto}")

        if fromOtherWindow:
            sourceWindow.destroy()
        if sp.skyldigBeløb - sp.konto > 0:
            udgår = False
            grunde, pantsatteGrunde, grundeMedHuse, aktiver = self.oversigtSpillersAktiver(sp)
            muligeSalg = []
            for g in pantsatteGrunde:
                muligeSalg.append(g)
            for g in grunde:
                muligeSalg.append(g)

            skaf_window = tk.Tk()
            skaf_window.title("Rekonstruering af din økonomi")
            txt_rekon = tk.Text(master=skaf_window)
            txt_rekon.pack()
            skafTekst = f"{sp.navn}, du har ikke nok likvider på din konto til at betale det skyldige beløb,\nsom er {sp.skyldigBeløb} kr\n"
            skafTekst += f"Der mangler {sp.skyldigBeløb - sp.konto} kr.\n"
            if aktiver + sp.konto > sp.skyldigBeløb:
                skafTekst += f"Så du er nødt til at sælge huse og/eller grunde og/eller pantsætte grunde.\n"
                skafTekst += f"Brug knapperne til at vælge, hvad du vil.\n"
                txt_rekon.insert("1.0", skafTekst)
                if len(grunde) > 0:
                    lbl_mps_head = tk.Label(master=skaf_window, text=f"Mulige pantsætninger:", width=15, bg="black", fg="white")
                    lbl_mps_head.pack(padx=2, pady=2)
                    frm_mps = tk.Frame(master=skaf_window, relief=tk.RAISED, borderwidth=1)
                    frm_mps.rowconfigure(0, minsize=1)
                    frm_mps.columnconfigure([0, 1], minsize=1)
                    frm_mps.pack(padx=2, pady=2)
                    i = 0
                    lbl_mps = []
                    btn_mps_send = []
                    for mps in grunde:
                        lbl_mps.append(tk.Label(master=frm_mps, text=f"{mps.navn}", width=15, bg="black", fg="white"))
                        lbl_mps[i].grid(row=i, column=0, padx=2, pady=2)
                        btn_mps_send.append(Button(master=frm_mps, width=200, height=20, bg="Navy", fg="white", text="Pantsæt", command=partial(
                            pantsæt, mps, i
                        )))
                        btn_mps_send[i].grid(row=i, column=1, padx=2, pady=2)
                        i += 1
                if len(muligeSalg) > 0:
                    lbl_ms_head = tk.Label(master=skaf_window, text=f"Mulige grundsalg:", width=15, bg="black", fg="white")
                    lbl_ms_head.pack(padx=2, pady=2)
                    frm_ms = tk.Frame(master=skaf_window, relief=tk.RAISED, borderwidth=1)
                    frm_ms.rowconfigure(0, minsize=1)
                    frm_ms.columnconfigure([0, 1], minsize=1)
                    frm_ms.pack(padx=2, pady=2)
                    i = 0
                    lbl_ms = []
                    btn_ms_send = []
                    for ms in muligeSalg:
                        lbl_ms.append(tk.Label(master=frm_ms, text=f"{ms.navn}", width=15, bg="black", fg="white"))
                        lbl_ms[i].grid(row=i, column=0, padx=2, pady=2)
                        btn_ms_send.append(Button(master=frm_ms, width=200, height=20, bg="DarkGreen", fg="white", text="Sælg", command=partial(
                            sælgGrund, ms, i
                        )))
                        btn_ms_send[i].grid(row=i, column=1, padx=2, pady=2)
                        i += 1
                if len(grundeMedHuse) > 0:
                    lbl_mhs_head = tk.Label(master=skaf_window, text=f"Mulige hussalg:", width=15, bg="black", fg="white")
                    lbl_mhs_head.pack(padx=2, pady=2)
                    frm_mhs = tk.Frame(master=skaf_window, relief=tk.RAISED, borderwidth=1)
                    frm_mhs.rowconfigure(0, minsize=1)
                    frm_mhs.columnconfigure([0, 1], minsize=1)
                    frm_mhs.pack(padx=2, pady=2)
                    i = 0
                    lbl_mhs = []
                    btn_mhs_send = []
                    for mhs in grundeMedHuse:
                        lbl_mhs.append(tk.Label(master=frm_mhs, text=f"{mhs.navn}", width=15, bg="black", fg="white"))
                        lbl_mhs[i].grid(row=i, column=0, padx=2, pady=2)
                        btn_mhs_send.append(Button(master=frm_mhs, width=200, height=20, bg="Maroon", fg="white", text="Sælg huse", command=partial(
                            sælgHuse, mhs, i
                        )))
                        btn_mhs_send[i].grid(row=i, column=1, padx=2, pady=2)
                        i += 1

            else:
                skafTekst += f"Dine aktiver udgør {aktiver} kr, og der er {sp.konto} kr på din konto. I alt {aktiver + sp.konto}.\n"
                skafTekst += f"Det skyldige beløb er {sp.skyldigBeløb}.\n"
                skafTekst += f"Du kan ikke skaffe penge nok til at dække det skyldige beløb og du udgår derfor af spillet.\n"
                skafTekst += f"Tryk på afslut for at gå til 'Udgå'.\n"
                udgår = True
                txt_rekon.insert("1.0", skafTekst)

            btn_fortryd = Button(master=skaf_window, width=200, bg="red", fg="white", text="Afslut", command=afslut)
            btn_fortryd.pack(padx=2, pady=2)
            skaf_window.mainloop()
        else:
            self.checkRekonstruktion(sp)
        pass

    def oversigtSpillersAktiver(self, sp):
        grunde = []
        pantsatteGrunde = []
        grundeMedHuse = []
        aktiver = 0
        for felt in self.felter:
            if felt.LaesFeltType() in ("Bryggeri", "Rederi") and felt.ejer == sp:
                if felt.pantsat:
                    pantsatteGrunde.append(felt)
                    aktiver += (felt.pris - felt.pantsaetningsVaerdi)
                    print("Pantsat grund: %s" %felt.navn)
                else:
                    grunde.append(felt)
                    aktiver += felt.pris
                    print(f"Grund, som ikke er pantsat: {felt.navn}")
            elif felt.LaesFeltType() in ("Gade") and felt.ejer == sp:
                if felt.gruppe.antalHuse() == 0:
                    if felt.pantsat:
                        pantsatteGrunde.append(felt)
                        aktiver += (felt.pris - felt.pantsaetningsVaerdi)
                        print("Pantsat grund: %s" %felt.navn)
                    else:
                        grunde.append(felt)
                        aktiver += felt.pris
                        print(f"Grund, som ikke er pantsat: {felt.navn}")
                else:
                    if felt.antalHuse >0:
                        grundeMedHuse.append(felt)
                        aktiver += felt.antalHuse * felt.husPris
                        print("Grund med huse: %s" %felt.navn)
        return grunde, pantsatteGrunde, grundeMedHuse, aktiver
    
    def terminerSpiller(self, sp):
        t = "Du kunne ikke rejse penge nok til at betale det skyldige beløb, og er derfor gået fallit og udgår af spillet."
        print(t)
        self.aktivSpiller.beskedTilSpiller(t)
        sp.bankerot = True
