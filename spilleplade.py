import tkinter as tk
from functools import partial
from tkmacosx import Button

class SpillePlade(object):

    def __init__(self, fields, players) -> None:
        self.fields = fields
        self.players = players
        fieldWidth = 130
        numHorizontal = 11
        numVertical = 9
        totalNumFields = 40

        window = tk.Tk()
        window.title("Matador")
        i = 0
        for field in self.fields:
            print(field["fieldName"], field["color"], field["fontColor"])
            if i < numHorizontal:
                field_row = 0
                field_column = i
            elif numHorizontal <= i <= numHorizontal+numVertical:
                field_row = i - numHorizontal + 1
                field_column = numHorizontal - 1
            elif numHorizontal+numVertical < i < numHorizontal*2 + numVertical:
                field_row = numVertical + 1
                field_column = len(fields) - numVertical - i - 1
            else:
                field_row = len(fields) - i
                field_column = 0

            frm_field = tk.Frame(master=window, relief=tk.RAISED, borderwidth=1)
            frm_field.grid(row=field_row, column=field_column, padx=3, pady=2)
            # field["frame"] = frm_field
            btn_field = Button(master=frm_field, width=fieldWidth, bg=field["color"], fg=field["fontColor"], text=field["fieldName"], command=partial(
                self.field_menu, i
            ))
            btn_field.pack(padx=2, pady=2)
            # field["button"] = btn_field
            if field["fieldType"] in ["Housing", "Shipping", "Brewery"]:
                lbl_field = tk.Label(master=frm_field, width=11, text=f"Owner: {field['owner']}")
            else:
                lbl_field = tk.Label(master=frm_field, width=11, text=f"   ")
            lbl_field.pack(padx=2, pady=2)
            field["lbl"] = lbl_field
            frm_pieces = tk.Frame(master=frm_field, relief=tk.RAISED, borderwidth=1)
            frm_pieces.rowconfigure(0, minsize=1)
            frm_pieces.columnconfigure([0,1,2,3], minsize=1)
            frm_pieces.pack(padx=2, pady=2)
            lbl_pl1 = tk.Label(master=frm_pieces, text="A")
            lbl_pl1.grid(row=0, column=0)
            field["piece_pl1"] = lbl_pl1
            lbl_pl2 = tk.Label(master=frm_pieces, text="B")
            lbl_pl2.grid(row=0, column=1)
            field["piece_pl2"] = lbl_pl2
            lbl_pl3 = tk.Label(master=frm_pieces, text="C")
            lbl_pl3.grid(row=0, column=2)
            field["piece_pl3"] = lbl_pl3
            lbl_pl4 = tk.Label(master=frm_pieces, text="D")
            lbl_pl4.grid(row=0, column=3)
            field["piece_pl4"] = lbl_pl4
            
            i += 1

        btn_roll_dice = Button(master=window, width=fieldWidth, bg="orange", fg="black", text="Roll the Dice", command=self.roll_dice)
        btn_roll_dice.grid(row=2, column=2)

        window.mainloop()

        pass

    def field_menu(self, fn):
        print(f"Field number {fn}")
        field_window = tk.Tk()
        field_window.title("Field Menu")
        lbl_fld_menu = tk.Label(master=field_window, text=f"Do something with field {fn}")
        lbl_fld_menu.pack(padx=5, pady=5)
        

    def roll_dice(self):
        self.fields[6]["lbl"]["text"] = "NEW!!!"
        self.fields[6]["lbl"]["fg"] = "red"
        self.fields[8]["piece_pl1"]["fg"] = "red"
        self.fields[18]["piece_pl2"]["fg"] = "blue"
        self.fields[19]["piece_pl3"]["fg"] = "green"
        self.fields[24]["piece_pl4"]["fg"] = "magenta"
