import tkinter as tk
from functools import partial
from tkmacosx import Button

class VælgSpil(object):

    def __init__(self) -> None:
        pass

    def vælgSpil(self, spil_liste):
        self.valgt_spil = spil_liste[0]
        def spilvalg(number):
            self.valgt_spil = spil_liste[number]
            print(f"I vælgSpil. Valgt spil: number {number}, name {spil_liste[number]['name']}")
            window.destroy()
            pass
        window = tk.Tk()
        window.title("Vælg Spil")
        i = 0
        for spil in spil_liste:
            frm_spil = tk.Frame(master=window, relief=tk.RAISED, borderwidth=1)
            frm_spil.grid(row=i, column=0, padx=3, pady=2)
            btn_field = Button(master=frm_spil, width=200, bg="blue", fg="white", text=spil["name"], command=partial(
                spilvalg, i
            ))
            btn_field.pack(padx=2, pady=2)
            i += 1
        window.mainloop()
        return self.valgt_spil