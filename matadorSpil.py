import random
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

class MatadorSpil(object):

    def __init__(self, spil):
        self.banken = Spiller("Banken", 100000, "black")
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

        self.fieldWidth = 130
        self.numHorizontal = 11
        self.numVertical = 9
        self.totalNumFields = 40
        self.player_message_width = 18
        self.player_message_height = 5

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
            # field["frame"] = frm_field
            btn_field = Button(master=frm_field, width=self.fieldWidth, bg=field.farve, fg=field.fontFarve, text=field.navn, command=partial(
                self.field_menu, i
            ))
            btn_field.pack(padx=2, pady=2)
            # field["button"] = btn_field
            if field.feltType in ["Gade", "Rederi", "Bryggeri"]:
                lbl_field = tk.Label(master=frm_field, width=11, text=f"Ejer: {field.ejer.navn}")
            else:
                lbl_field = tk.Label(master=frm_field, width=11, text=f"   ")
            lbl_field.pack(padx=2, pady=2)
            field.lbl = lbl_field
            frm_pieces = tk.Frame(master=frm_field, relief=tk.RAISED, borderwidth=1)
            frm_pieces.rowconfigure(0, minsize=1)
            frm_pieces.columnconfigure([0,1,2,3], minsize=1)
            frm_pieces.pack(padx=2, pady=2)
            lbl_pls = []
            for pl in range(0, 4):
                lbl_pl = tk.Label(master=frm_pieces, text=self.player_pieces[pl], fg="black", bg="black")
                lbl_pl.grid(row=0, column=pl)
                lbl_pls.append(lbl_pl)
            field.piece_pl = lbl_pls
            
            i += 1
        
        for sp in range(len(self.spillere)):
            self.felter[self.spillere[sp].feltnr].piece_pl[sp]["fg"] = self.spillere[sp].farve

        frm1_players = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm1_players.grid(row=2, column=2, padx=3, pady=0)
        lbl_players_name = tk.Label(master=frm1_players, text=f"Spiller:", width=15)
        lbl_players_name.pack()
        lbl_players_account = tk.Label(master=frm1_players, text=f"Konto:", width=15)
        lbl_players_account.pack()
        lbl_players_roll = tk.Label(master=frm1_players, text=f"Formue:", width=15)
        lbl_players_roll.pack()

        frm2_players = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm2_players.grid(row=3, column=2, padx=3, pady=0)
        lbl_players_assets = tk.Label(master=frm2_players, text=f"Antal grunde:", width=15)
        lbl_players_assets.pack()
        lbl_players_numhouses = tk.Label(master=frm2_players, text=f"Total Pris for grunde:", width=15)
        lbl_players_numhouses.pack()
        lbl_players_pricehouses = tk.Label(master=frm2_players, text=f"Antal grunde pantsat:", width=15)
        lbl_players_pricehouses.pack()

        frm3_players = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm3_players.grid(row=4, column=2, padx=3, pady=0)
        lbl_players_assets = tk.Label(master=frm3_players, text=f"Antal grupper:", width=15)
        lbl_players_assets.pack()
        lbl_players_numhouses = tk.Label(master=frm3_players, text=f"Antal Huse:", width=15)
        lbl_players_numhouses.pack()
        lbl_players_pricehouses = tk.Label(master=frm3_players, text=f"Total Pris for huse:", width=15)
        lbl_players_pricehouses.pack()

        frm4_players = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm4_players.grid(row=5, column=2, padx=3, pady=0)
        lbl_players_assets = tk.Label(master=frm4_players, text=f"Fængslet?:", width=15)
        lbl_players_assets.pack()
        lbl_players_numhouses = tk.Label(master=frm4_players, text=f"Runder i fængsel:", width=15)
        lbl_players_numhouses.pack()
        lbl_players_pricehouses = tk.Label(master=frm4_players, text=f"Antal benådningskort:", width=15)
        lbl_players_pricehouses.pack()
        
        frm5_players = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm5_players.grid(row=6, column=2, padx=3, pady=0)
        lbl_players_assets = tk.Label(master=frm5_players, text=f"Sidste slag:", width=15)
        lbl_players_assets.pack()
        lbl_players_numhouses = tk.Label(master=frm5_players, text=f"Felt:", width=15)
        lbl_players_numhouses.pack()
        lbl_players_pricehouses = tk.Label(master=frm5_players, text=f"Til felt:", width=15)
        lbl_players_pricehouses.pack()
        
        frm6_players = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
        frm6_players.grid(row=7, column=2, padx=3, pady=0)
        txt_players_message = tk.Text(master=frm6_players, width=self.player_message_width, height=self.player_message_height)
        txt_players_message.pack()
        txt_players_message.insert(tk.END, "Besked til spilleren")
        # lbl_players_message = tk.Label(master=frm6_players, text="Besked til spilleren", width=15, height=3)
        # lbl_players_message.pack()

        j = 0
        for player in self.spillere:
            frm1_player = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
            frm1_player.grid(row=2, column=3+j, padx=3, pady=0)
            lbl_player_name = tk.Label(master=frm1_player, text=f"{player.navn}", bg=player.farve, width=13)
            lbl_player_name.pack(fill=tk.X)
            lbl_player_account = tk.Label(master=frm1_player, text=f"{player.konto}", width=13)
            lbl_player_account.pack(fill=tk.X)
            player.lbl_account = lbl_player_account
            lbl_player_roll = tk.Label(master=frm1_player, text=f"{player.formue}", width=13)
            lbl_player_roll.pack(fill=tk.X)
            player.lbl_roll = lbl_player_roll

            frm2_player = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1, width=13)
            frm2_player.grid(row=3, column=3+j, padx=3, pady=0)
            lbl_player_assets = tk.Label(master=frm2_player, text=f"{player.totalAntalGrunde}", width=13)
            lbl_player_assets.pack(fill=tk.X)
            player.lbl_assets = lbl_player_assets
            lbl_player_numhouses = tk.Label(master=frm2_player, text=f"{player.koebsPrisGrunde}", width=13)
            lbl_player_numhouses.pack(fill=tk.X)
            player.lbl_numhouses = lbl_player_numhouses
            lbl_player_pricehouses = tk.Label(master=frm2_player, text=f"{player.antalGrundePantsat}", width=13)
            lbl_player_pricehouses.pack(fill=tk.X)
            player.lbl_pricehouses = lbl_player_pricehouses

            frm3_player = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
            frm3_player.grid(row=4, column=3+j, padx=3, pady=0)
            lbl_player_assets = tk.Label(master=frm3_player, text=f"{player.antalGrupper}", width=13)
            lbl_player_assets.pack(fill=tk.X)
            player.lbl_assets = lbl_player_assets
            lbl_player_numhouses = tk.Label(master=frm3_player, text=f"{player.totalAntalHuse}", width=13)
            lbl_player_numhouses.pack(fill=tk.X)
            player.lbl_numhouses = lbl_player_numhouses
            lbl_player_pricehouses = tk.Label(master=frm3_player, text=f"{player.koebsPrisHuse}", width=13)
            lbl_player_pricehouses.pack(fill=tk.X)
            player.lbl_pricehouses = lbl_player_pricehouses

            frm4_player = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
            frm4_player.grid(row=5, column=3+j, padx=3, pady=0)
            lbl_player_assets = tk.Label(master=frm4_player, text=f"{player.faengslet}", width=13)
            lbl_player_assets.pack(fill=tk.X)
            player.lbl_assets = lbl_player_assets
            lbl_player_numhouses = tk.Label(master=frm4_player, text=f"{player.antalRunderIFaengsel}", width=13)
            lbl_player_numhouses.pack(fill=tk.X)
            player.lbl_numhouses = lbl_player_numhouses
            lbl_player_pricehouses = tk.Label(master=frm4_player, text=f"{player.antalBenaadningsKort}", width=13)
            lbl_player_pricehouses.pack(fill=tk.X)
            player.lbl_pricehouses = lbl_player_pricehouses

            frm5_player = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
            frm5_player.grid(row=6, column=3+j, padx=3, pady=0)
            lbl_player_assets = tk.Label(master=frm5_player, text=f"{player.slag}", width=13)
            lbl_player_assets.pack(fill=tk.X)
            player.lbl_assets = lbl_player_assets
            lbl_player_numhouses = tk.Label(master=frm5_player, text=f"{player.feltnr}", width=13)
            lbl_player_numhouses.pack(fill=tk.X)
            player.lbl_numhouses = lbl_player_numhouses
            lbl_player_pricehouses = tk.Label(master=frm5_player, text=f"{player.tilFelt}", width=13)
            lbl_player_pricehouses.pack(fill=tk.X)
            player.lbl_pricehouses = lbl_player_pricehouses

            frm6_player = tk.Frame(master=self.window, relief=tk.RAISED, borderwidth=1)
            frm6_player.grid(row=7, column=3+j, padx=3, pady=0)
            txt_player_message = tk.Text(master=frm6_player, width=self.player_message_width, height=self.player_message_height)
            txt_player_message.pack()
            txt_player_message.insert(tk.END, f"{player.besked}")
            # lbl_player_message = tk.Label(master=frm6_player)

            j += 1

        btn_roll_dice = Button(master=self.window, width=self.fieldWidth, bg="orange", fg="black", text="Roll the Dice", command=self.roll_dice)
        btn_roll_dice.grid(row=3, column=8)

        self.window.mainloop()
        pass

    def field_menu(self, fn):
        print(f"Field number {fn}")
        field_window = tk.Tk()
        field_window.title("Field Menu")
        lbl_fld_menu = tk.Label(master=field_window, text=f"Do something with field {fn}")
        lbl_fld_menu.pack(padx=5, pady=5)
        pass
        
    def roll_dice(self):
        self.mRound += 1
        terningSum, toEns = self.rafleBaeger.ryst()
        print(f"In roll_dice, terningSum: {terningSum}")
        if self.aktivSpiller.faengslet:
            print("***** Du er i fængsel *****")
            self.felter[self.aktivSpiller.feltnr].faengselsRunde(self.aktivSpiller, toEns)
        else:
            restBeloeb = 0
            self.aktivSpiller.tilFelt = (self.aktivSpiller.feltnr + terningSum) % len(self.felter)
            destFelt = self.felter[self.aktivSpiller.tilFelt]
            for _ in range(terningSum):
                self.felter[self.aktivSpiller.feltnr].piece_pl[self.aktivSpillerNo]["fg"] = "black"
                self.felter[self.aktivSpiller.feltnr].piece_pl[self.aktivSpillerNo]["bg"] = "black"
                self.aktivSpiller.feltnr = (self.aktivSpiller.feltnr + 1) % len(self.felter)
                self.felter[self.aktivSpiller.feltnr].passerer(self.aktivSpiller, self.banken)
                self.felter[self.aktivSpiller.feltnr].piece_pl[self.aktivSpillerNo]["fg"] = self.aktivSpiller.farve
                self.felter[self.aktivSpiller.feltnr].piece_pl[self.aktivSpillerNo]["bg"] = self.aktivSpiller.farve
                # sleep(5)
            
            print("Du rykker til felt nummer %s, %s" %(self.aktivSpiller.tilFelt+1, destFelt.navn))
            kreditorType, skyldigBeloeb, auktion = destFelt.landet(self.aktivSpiller, terningSum, self.banken)

        self.felter[6].lbl["text"] = "NEW!!!"
        self.felter[6].lbl["fg"] = "red"
        # self.felter[8].piece_pl[0]["fg"] = "red"
        # self.felter[18].piece_pl[1]["fg"] = "blue"
        # self.felter[19].piece_pl[2]["fg"] = "green"
        # self.felter[24].piece_pl[3]["fg"] = "magenta"
        pass

    def svarJaEllerNej(self, tekst):
        def svarJa():
            svar = True
            answer_window.destroy()
            pass
        def svarNej():
            svar = False
            answer_window.destroy()
            pass
        svar = True
        answer_window = tk.Tk()
        answer_window.title("Svar venligst")
        txt_question = tk.Text(master=answer_window)
        txt_question.pack()
        txt_question.insert("1.0", tekst)
        btn_ja = Button(master=answer_window, width=200, bg="blue", fg="white", text="Ja", command=svarJa)
        btn_ja.pack(padx=2, pady=2)
        btn_nej = Button(master=answer_window, width=200, bg="blue", fg="white", text="Nej", command=svarNej)
        btn_nej.pack(padx=2, pady=2)
        answer_window.mainloop()
        return svar

    def initierSpillere(self, players):
        spillere = []
        for player in players:
            spiller = Spiller(player["playerName"], player["account"], player["color"])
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
            spiller.harPasseretStart = True # player["didPassStart"]
            # spiller.besked = player["message"]
            spiller.spørgsmål = player["question"]
            spillere.append(spiller)
        return spillere

    def blandProevLykkenStak(self):
        random.shuffle(self.proevLykkenStak)
        pass

    def checkProevLykken(self, checkFelt):
        # print("***********************")
        # testProevLykkenStak()
        proevLykkenKort = self.proevLykkenStak.pop()
        # print("***********************")
        # print("Type: %s, Tekst: %s" %(proevLykkenKort.plType, proevLykkenKort.tekst))
        # print("***********************")
        skyldigBeloeb = proevLykkenKort.eksekver(self.aktivSpiller, self.banken)
        self.proevLykkenStak.insert(0, proevLykkenKort)
        # testProevLykkenStak()
        # print("***********************")
        if self.aktivSpiller.TilAlleDeAndre:
            self.delUd(self.aktivSpiller, proevLykkenKort)
        if self.aktivSpiller.modtagFraDeAndre:
            self.modtagFraAndreSpillere(self.aktivSpiller, proevLykkenKort)
        return skyldigBeloeb, proevLykkenKort.laesTekst()
        
    def delUd(self, giver, PLKort):
        for sp in self.spillere:
            if sp != giver:
                giver.betal(sp, PLKort.beloeb)
                print("%s modtog %s kr fra %s." %(sp.navn, PLKort.beloeb, giver.navn))
        self.aktivSpiller.TilAlleDeAndre = False
        pass

    def modtagFraAndreSpillere(self, modtager, PLKort):
        for sp in self.spillere:
            if sp != modtager:
                sp.betal(modtager, PLKort.beloeb)
                print("%s modtog %s kr fra %s." %(modtager.navn, PLKort.beloeb, sp.navn))
        self.aktivSpiller.modtagFraDeAndre = False
        pass

    def oversigtGrunde(self):
        print("")
        i = 1
        print("OVERSIGT OVER GRUNDE:")
        for felt in self.felter:
            if felt.LaesFeltType() in ("Gade", "Rederi", "Bryggeri"):
                if felt.LaesFeltType() in ("Gade"):
                    print(" %s. Feltnavn: %s. Gruppenavn: %s. Ejer: %s. Antal huse: %s." %(i ,felt.navn, felt.gruppe.navn, felt.ejer.navn, felt.antalHuse))
                else:
                    print(" %s. Feltnavn: %s. Gruppenavn: %s. Ejer: %s." %(i ,felt.navn, felt.gruppe.navn, felt.ejer.navn))
            i += 1
        pass

    def oversigtGrupper(self):
        i = 1
        print("OVERSIGT OVER GRUPPER:")
        for gruppe in self.grupper:
            print(" %s. Gruppenavn: %s. Ejer: %s." %(i, gruppe.navn, gruppe.ejer.navn))
            i += 1
        pass

    def oversigtGrundeEjetAfSpiller(self, sp):
        i = 1
        for felt in self.felter:
            if felt.LaesFeltType() in ("Gade", "Rederi", "Bryggeri"):
                if felt.ejer == sp:
                    if felt.LaesFeltType() in ("Gade"):
                        print(" %s. Feltnavn: %s. Gruppenavn: %s. Antal huse: %s." %(i ,felt.navn, felt.gruppe.navn, felt.antalHuse))
                    else:
                        print(" %s. Feltnavn: %s. Gruppenavn: %s." %(i ,felt.navn, felt.gruppe.navn))
                    if felt.pantsat:
                        print("  --- Den er pantsat ---")
            i += 1
        pass

    def oversigtGrupperEjetAfSpiller(self, sp):
        i = 1
        for gruppe in self.grupper:
            if gruppe.ejer == sp:
                print(" %s. Gruppenavn: %s." %(i, gruppe.navn))
            i += 1
        pass

    def oversigtGadeGrupperEjetAfSpiller(self, sp):
        i = 1
        gadeGrupper = []
        for gruppe in self.grupper:
            if gruppe.ejer == sp and gruppe.gruppeType == "Gade":
                gadeGrupper.append(i)
            i += 1
        return gadeGrupper


    def oversigtSpiller(self, sp):
        print("")
        print("SPILLEROVERSIGT: %s" %sp.navn)
        print(" # Konto: %s kr" %sp.konto)
        print(" # Købspris, grunde: %s kr" %sp.koebsPrisGrunde)
        print(" # Købspris, huse: %s kr" %sp.koebsPrisHuse)
        print(" # Formue: %s kr" %sp.formue)
        print(" # Antal benådningskort: %s" %sp.antalBenaadningsKort)
        print(" # Antal pantsatte grunde: %s" %sp.antalGrundePantsat)
        print(" # Total pantsætningsværdi: %s" %sp.vaerdiPantsat)
        print(" # %s ejer disse grunde:" %sp.navn)
        self.oversigtGrundeEjetAfSpiller(sp)
        print(" # %s ejer disse grupper:" %sp.navn)
        self.oversigtGrupperEjetAfSpiller(sp)
        pass

    def aktivSpillerMenu(self):
        valg = "X"
        while valg not in ("T", ""):
            valg = self.aktivSpiller.spillerMenu()
            if valg == "O":
                self.oversigtSpiller(self.aktivSpiller)
            elif valg == "A":
                self.oversigtGrunde()
                self.oversigtGrupper()
            elif valg == "G":
                self.bytGrunde()
            elif valg == "H":
                self.bygHuse(self.aktivSpiller)
            elif valg == "B":
                self.pantsætninger("afpantsæt")
            elif valg == "P":
                self.pantsætninger("pantsæt")
            elif valg in ("T", ""):
                print("Vi ruller videre!")
            elif valg == "S":
                self.spilletErSlut = True
            else:
                print("Tag dig lige lidt sammen, ikke...")
        pass

    def pantsætninger(self, operation):
        def vælgGrund(tekst, grundArray):
            grundnr = 1000
            print("")
            print("Liste over grunde, der kan %s:" %tekst)
            i = 1
            for grund in grundArray:
                print("%s. %s, pantsætningsværdi: %s kr." %(i, grund.navn, grund.pantsaetningsVaerdi))
                i += 1
            while grundnr == 1000:
                try:
                    valg = input("Vælg en grund ved at indtaste nummeret fra listen. Indtast 0, hvis du er færdig. ")
                    if int(valg) <= len(ikkePantsatteGrunde) and int(valg) >= 0:
                        grundnr = int(valg)
                    else:
                        print("Du skal indtaste et tal mellem 0 og %s." %len(ikkePantsatteGrunde))
                except:
                    print("Du skal indtaste et tal!!")
            return grundnr
        pantsatteGrunde = []
        ikkePantsatteGrunde = []
        grundnr = 1000
        for felt in self.felter:
            if (felt.LaesFeltType() in ("Bryggeri", "Rederi") and felt.ejer == self.aktivSpiller) or (felt.LaesFeltType() in ("Gade") and felt.ejer == self.aktivSpiller and felt.antalHuse == 0):
                if felt.pantsat:
                    pantsatteGrunde.append(felt)
                else:
                    ikkePantsatteGrunde.append(felt)
        if operation == "pantsæt":
            while len(ikkePantsatteGrunde) > 0 and grundnr != 0:
                grundnr = vælgGrund("pantsættes", ikkePantsatteGrunde)
                if grundnr != 0:
                    self.aktivSpiller.pantsaetGrund(ikkePantsatteGrunde[grundnr-1], self.banken)
                    pantsatteGrunde.append(ikkePantsatteGrunde[grundnr-1])
                    ikkePantsatteGrunde.pop(grundnr-1)
        elif operation == "afpantsæt":
            while len(pantsatteGrunde) > 0 and grundnr != 0:
                grundnr = vælgGrund("afpantsættes", pantsatteGrunde)
                if grundnr != 0:
                    self.aktivSpiller.afPantsaetGrund(pantsatteGrunde[grundnr-1], self.banken)
                    ikkePantsatteGrunde.append(pantsatteGrunde[grundnr-1])
                    pantsatteGrunde.pop(grundnr-1)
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
            elif spEjerEn(sp, gruppe) and gruppe.alleSolgt:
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
                            self.udfoerGrundByt(self.aktivSpiller, grund1, gruppeEjerTo.ejerAfEn, grund2)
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
                        self.udfoerGrundByt(self.aktivSpiller, grund1, gruppeEjerTo.ejerAfEn, grund2)
                        
        if matchEn and not matchTo:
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
                                self.udfoerGrundByt(sp, grund1, grund1.ejer, grund2)
        print("Så kan jeg ikke gøre mere i denne omgang")
        pass

    def udfoerGrundByt(self, sp1, grund1, sp2, grund2):
        print("%s vil bytte %s, pris %s, med %s, pris %s, som ejes af %s" %(sp1.navn, grund2.navn, grund2.pris, grund1.navn, grund1.pris, sp2.navn))
        if input("Accepterer I begge dette bytte og at betale prisforskellen? ") in ("y", "j", "yes", "ja", "Y", "J", "Yes", "Ja"):
            if grund2.pris > grund1.pris:
                print("Prisforskellen er %s, som %s skal betale til %s" %(grund2.pris-grund1.pris, sp2.navn, sp1.navn))
                sp2.betal(sp1, grund2.pris-grund1.pris)
            else:
                print("Prisforskellen er %s, som %s skal betale til %s" %(grund1.pris-grund2.pris, sp1.navn, sp2.navn))
                sp1.betal(sp2, grund1.pris-grund2.pris)
            grund2.aendreEjer(sp2)
            grund2.gruppe.opdaterGruppe(sp2)
            grund1.aendreEjer(sp1)
            grund1.gruppe.opdaterGruppe(sp1)
        pass

    def bytGrunde(self):
        print("- - - - - - - - - - - - - - - - - - - - - - - - - - - - -")
        print("Du ejer disse grunde:")
        self.oversigtGrundeEjetAfSpiller(self.aktivSpiller)
        for sp in self.spillere:
            if sp != self.aktivSpiller:
                print("")
                print("%s ejer disse grunde:" %sp.navn)
                self.oversigtGrundeEjetAfSpiller(sp)
        self.findGruppeTilGrundByt(self.aktivSpiller)
        pass
        
    def bygHuse(self, sp):
        print("- - - - - - - - - - - - - - - - - - - - - - - - - - - - -")
        valgtGruppe = 1000
        while valgtGruppe == 1000:
            try:
                g = input("hvilken gruppe vil du bygge huse på? (indtast gruppens nummer). Tast 0, hvis du har fortrudt ")
                if int(g) in self.oversigtGadeGrupperEjetAfSpiller(sp) or int(g) == 0:
                    valgtGruppe = int(g)
                else:
                    print("Ugyldig gruppe nummer, prøv igen..")
            except ValueError:
                print("Du skal indtaste et tal!!")
        if valgtGruppe != 0:
            j=0
            while self.grupper[j].nummer != valgtGruppe:
                j += 1
            gruppe = self.grupper[j]
            gruppe.bygHuse(sp)
        pass

    def auktion(self, grund):
        sp = grund.ejer
        salgsPris = grund.returPris - grund.pantsaetningsVaerdi*grund.pantsat
        budVilje = False
        sidsteBud = False
        byder1 = self.banken
        print("Auktion. %s sælges til højestbydende" %grund.navn)
        if grund.pantsat:
            print("%s er pantsat. Bydere skal byde en pris, der tager højde for, at den skal afpantsættes for %s kr." %(grund.navn, grund.pantsaetningsVaerdi))
        print("Mindstebud er %s" %salgsPris)
        while not sidsteBud:
            sidsteBud = True
            for køber in self.spillere:
                if køber != sp and køber != self.aktivSpiller and not køber.bankerot:
                    if køber.konto > salgsPris:
                        if input("%s, vil du byde på %s? " %(køber.navn, grund.navn)) in ("y", "j", "yes", "ja", "Y", "J", "Yes", "Ja"):
                            budPris = 1
                            budVilje = True
                            sidsteBud = False
                            while budPris == 1:
                                try:
                                    g = input("Hvad er dit bud? (minimum %s, maksimum er indestående på din konto %s) " %(salgsPris, køber.konto))
                                    if salgsPris < int(g) and int(g) < køber.konto:
                                        budPris = int(g)
                                        print("Budpris: %s" %budPris)
                                    else:
                                        print("Ugyldigt bud, prøv igen..")
                                except ValueError:
                                    print("Du skal indtaste et tal!!")
                            if budPris > salgsPris:
                                salgsPris = budPris
                                byder1 = køber
                                print("Højeste bud er nu %s. Byder er %s." %(salgsPris, byder1.navn))
                    else:
                        print("%s, du har ikke råd til at være med i denne auktion" %køber.navn)
        if budVilje and byder1.navn != "Banken":
            print("%s køber %s." %(byder1.navn, grund.navn))
            salgsPris = sp.saelgGrund(grund, byder1, salgsPris)
        else:
            if sp == self.banken:
                print("Ingen ville købe grunden. Banken beholder den.")
            else:
                print("%s kunne ikke sælges på auktion. Den bliver solgt til Banken" %grund.navn)
                salgsPris = sp.saelgGrund(grund, self.banken, 0)
        return salgsPris

    def saelgGrund(self, sp, grund):
        salgsPris = 0
        if input("Vil du sælge grunden til Banken (B) eller på auktion? Auktion kan give flest penge. ") in ("B", "Banken", "Bank", "banken", "bank"):
            salgsPris = sp.saelgGrund(grund, self.banken, 0)
        else:
            salgsPris = self.auktion(grund)
        return salgsPris

    def skafPenge(self, sp, skyldigBeloeb):
        def pantsaet(rbp):
            for muligPantsaetning in muligePantsaetninger:
                if rbp > 0:
                    if input("Vil du pantsætte %s? Det giver %s kr. " %(muligPantsaetning.navn ,muligPantsaetning.pantsaetningsVaerdi)) in ("y", "j", "yes", "ja", "Y", "J", "Yes", "Ja"):
                        sp.pantsaetGrund(muligPantsaetning, self.banken)
                        rbp -= muligPantsaetning.pantsaetningsVaerdi
                        print("Pantsatte %s." %muligPantsaetning.navn)
            return rbp
        def saelgGrunde(rbs):
            for muligSalg in muligeSalg:
                if rbs > 0:
                    if input("Vil du sælge %s? " %muligSalg.navn) in ("y", "j", "yes", "ja", "Y", "J", "Yes", "Ja"):
                        rbs -= self.saelgGrund(sp, muligSalg)
                        print("Solgte %s." %muligSalg.navn)
            return rbs
        def saelgHuse(rbh):
            for gruppe in self.grupper:
                if gruppe.ejer == sp and gruppe.gruppeType == "Gade" and rbh > 0:
                    antalHuse = gruppe.antalHuse()
                    if antalHuse > 0:
                        if input("Vil du sælge huse i gruppen %s? " % gruppe.navn) in ("y", "j", "yes", "ja", "Y", "J", "Yes", "Ja"):
                            rbh = gruppe.saelgHuse(sp, rbh)
                            print("Solgte huse i %s." %gruppe.navn)
            return rbh
        def skafPengeMenu(rb):
            def menu():
                muligeValg = []
                print("")
                print("hvordan vil du skaffe penge?")
                if len(muligePantsaetninger) > 0:
                    print(" # Pantsætte grunde: P")
                    muligeValg.append("P")
                if len(muligeSalg) > 0:
                    print(" # Sælge grunde: S")
                    muligeValg.append("S")
                if len(muligeHusSalg) > 0:
                    print(" # Sælge huse til halvdelen af købsprisen: H")
                    muligeValg.append("H")
                valg = input("Foretag dit valg: ")
                return muligeValg, valg
            valg = "X"
            muligeValg = []
            while valg not in muligeValg:
                muligeValg, valg = menu()
                if valg == "P" and "P" in muligeValg:
                    rb = pantsaet(rb)
                elif valg == "S" and "S" in muligeValg:
                    rb = saelgGrunde(rb)
                elif valg == "H" and "H" in muligeValg:
                    rb = saelgHuse(rb)
                else:
                    print("Tag dig lige lidt sammen, ikke...")
            return rb
        def potentiale():
            muligePantsaetninger = []
            muligeSalg = []
            muligeHusSalg = []
            for felt in self.felter:
                if felt.LaesFeltType() in ("Bryggeri", "Rederi") and felt.ejer == sp:
                    muligeSalg.append(felt)
                    # print("Muligt salg: %s" %felt.navn)
                    if not felt.pantsat:
                        muligePantsaetninger.append(felt)
                        # print("Mulig pantsætning: %s" %felt.navn)
                elif felt.LaesFeltType() in ("Gade") and felt.ejer == sp:
                    if felt.gruppe.antalHuse() == 0:
                        muligeSalg.append(felt)
                        # print("Muligt salg: %s" %felt.navn)
                        if not felt.pantsat:
                            muligePantsaetninger.append(felt)
                            # print("Mulig pantsætning: %s" %felt.navn)
                    else:
                        if felt.antalHuse >0:
                            muligeHusSalg.append(felt)
                            # print("Muligt hussalg fra grunden %s" %felt.navn)
            for p in muligePantsaetninger:
                print("Mulig pantsætning: %s" %p.navn)
            for salg in muligeSalg:
                print("Muligt salg: %s" %salg.navn)
            for hs in muligeHusSalg:
                print("Muligt hussalg fra grunden %s" %hs.navn)
            return muligePantsaetninger, muligeSalg, muligeHusSalg
        
        restBeloeb = skyldigBeloeb
        print("Er startet på at skaffe penge. Der skal skaffes %s" %restBeloeb)
        muligePantsaetninger, muligeSalg, muligeHusSalg = potentiale()
        while (len(muligePantsaetninger) > 0 or len(muligeSalg) > 0 or len(muligeHusSalg) > 0) and restBeloeb > 0:
            print("Restbeløb er nu: %s" %restBeloeb)
            restBeloeb = skafPengeMenu(restBeloeb)
            if restBeloeb <= 0:
                print("Hele det skyldige beløb blev skaffet")
            else:
                muligePantsaetninger, muligeSalg, muligeHusSalg = potentiale()
        return restBeloeb
    
    def terminerSpiller(self, sp):
        sp.bankerot = True
