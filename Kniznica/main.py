import tkinter as tk
from tkinter import messagebox, ttk
from kniznica_logic import Kniznica


class KniznicaGUI:
    def __init__(self, root):
        self.kniznica = Kniznica()
        self.root = root
        self.root.title("Knižničný Informačný Systém")
        self.root.geometry("1000x700")

        self.docasny_kosik = {}
        self.vytvor_hornu_listu()

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True)

        self.tab_knihy = tk.Frame(self.notebook)
        self.tab_pouzivatelia = tk.Frame(self.notebook)
        self.tab_objednavky = tk.Frame(self.notebook)
        self.tab_karta = tk.Frame(self.notebook)

        self.notebook.add(self.tab_knihy, text=" Sklad kníh ")
        self.notebook.add(self.tab_pouzivatelia, text=" Registrácia čitateľov ")
        self.notebook.add(self.tab_objednavky, text=" Správa objednávok ")
        self.notebook.add(self.tab_karta, text=" Karta čitateľa (História) ")

        self.vytvor_panel_knihy()
        self.vytvor_panel_pouzivatelov()
        self.vytvor_panel_objednavok()
        self.vytvor_panel_karta()

        self.predvypln_ukazkove_data()
        self.aktualizuj_vsetky_pohlady()

    def vytvor_hornu_listu(self):
        frame_nastroje = tk.Frame(self.root, bg="#e0e0e0", height=40)
        frame_nastroje.pack(fill=tk.X, side=tk.TOP)
        btn_undo = tk.Button(frame_nastroje, text="↩ Zrušiť akciu", command=self.akcia_undo, bg="#ffcccb")
        btn_undo.pack(side=tk.LEFT, padx=10, pady=5)
        btn_redo = tk.Button(frame_nastroje, text="↪ Opakovať akciu", command=self.akcia_redo, bg="#ccffcc")
        btn_redo.pack(side=tk.LEFT, padx=10, pady=5)

    def predvypln_ukazkove_data(self):
        self.kniznica.pridaj_knihu("Duna", "Frank Herbert", "Sci-Fi", 10)
        self.kniznica.pridaj_knihu("Zaklínač", "Andrzej Sapkowski", "Fantasy", 5)
        self.kniznica.registruj_pouzivatela("Jozef", "Mak", "0900123456")

    def vytvor_panel_knihy(self):
        frame_pridat = tk.LabelFrame(self.tab_knihy, text="Naskladniť novú knihu", padx=10, pady=10)
        frame_pridat.pack(fill=tk.X, padx=10, pady=10)

        tk.Label(frame_pridat, text="Názov:").grid(row=0, column=0, padx=5, pady=5)
        self.vstup_nazov = tk.Entry(frame_pridat, width=20)
        self.vstup_nazov.grid(row=0, column=1)
        tk.Label(frame_pridat, text="Autor:").grid(row=0, column=2, padx=5, pady=5)
        self.vstup_autor = tk.Entry(frame_pridat, width=20)
        self.vstup_autor.grid(row=0, column=3)
        tk.Label(frame_pridat, text="Žáner:").grid(row=1, column=0, padx=5, pady=5)
        self.vstup_zaner = tk.Entry(frame_pridat, width=20)
        self.vstup_zaner.grid(row=1, column=1)
        tk.Label(frame_pridat, text="Počet kusov:").grid(row=1, column=2, padx=5, pady=5)
        self.vstup_pocet = tk.Entry(frame_pridat, width=10)
        self.vstup_pocet.insert(0, "1")
        self.vstup_pocet.grid(row=1, column=3)

        btn_pridat = tk.Button(frame_pridat, text="Pridať do skladu", command=self.akcia_pridaj_knihu)
        btn_pridat.grid(row=0, column=4, rowspan=2, padx=20)

        cols = ("Nazov", "Autor", "Zaner", "Kusy", "Stav")
        self.tabulka_knihy = ttk.Treeview(self.tab_knihy, columns=cols, show="headings")
        for col in cols: self.tabulka_knihy.heading(col, text=col)
        self.tabulka_knihy.pack(fill=tk.BOTH, expand=True, padx=10, pady=(10, 0))

        btn_zmaz_knihu = tk.Button(self.tab_knihy, text="🗑 Zmazať vybranú knihu z databázy",
                                   command=self.akcia_zmaz_knihu, bg="#ff6666", fg="white")
        btn_zmaz_knihu.pack(anchor="e", padx=10, pady=5)

    def vytvor_panel_pouzivatelov(self):
        frame_reg = tk.LabelFrame(self.tab_pouzivatelia, text="Evidencia nového čitateľa", padx=10, pady=10)
        frame_reg.pack(fill=tk.X, padx=10, pady=10)

        tk.Label(frame_reg, text="Meno:").grid(row=0, column=0)
        self.vstup_meno = tk.Entry(frame_reg)
        self.vstup_meno.grid(row=0, column=1, padx=5, pady=5)
        tk.Label(frame_reg, text="Priezvisko:").grid(row=0, column=2)
        self.vstup_priez = tk.Entry(frame_reg)
        self.vstup_priez.grid(row=0, column=3, padx=5, pady=5)
        tk.Label(frame_reg, text="Telefón:").grid(row=1, column=0)
        self.vstup_tel = tk.Entry(frame_reg)
        self.vstup_tel.grid(row=1, column=1, padx=5, pady=5)

        btn_reg = tk.Button(frame_reg, text="Zaregistrovať do systému", command=self.akcia_registruj)
        btn_reg.grid(row=0, column=4, rowspan=2, padx=20)

        cols = ("Cislo", "Meno", "Priezvisko", "Telefon")
        self.tabulka_pouz = ttk.Treeview(self.tab_pouzivatelia, columns=cols, show="headings")
        for col in cols: self.tabulka_pouz.heading(col, text=col)
        self.tabulka_pouz.pack(fill=tk.BOTH, expand=True, padx=10, pady=(10, 0))

        btn_zmaz_pouz = tk.Button(self.tab_pouzivatelia, text="🗑 Zmazať vybraného čitateľa",
                                  command=self.akcia_zmaz_pouzivatela, bg="#ff6666", fg="white")
        btn_zmaz_pouz.pack(anchor="e", padx=10, pady=5)

    def vytvor_panel_objednavok(self):
        frame_lava = tk.LabelFrame(self.tab_objednavky, text="Nová objednávka", padx=10, pady=10)
        frame_lava.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        tk.Label(frame_lava, text="Členské číslo čitateľa:").pack(anchor="w")
        self.vstup_clenske = tk.Entry(frame_lava)
        self.vstup_clenske.pack(fill=tk.X, pady=2)

        tk.Label(frame_lava, text="Vyber knihu zo zoznamu:").pack(anchor="w", pady=(10, 0))
        self.zoznam_knih_gui = tk.Listbox(frame_lava, height=5)
        self.zoznam_knih_gui.pack(fill=tk.X, pady=2)

        frame_mnozstvo = tk.Frame(frame_lava)
        frame_mnozstvo.pack(fill=tk.X, pady=2)
        tk.Label(frame_mnozstvo, text="Počet kusov:").pack(side=tk.LEFT)
        self.vstup_mnozstvo = tk.Entry(frame_mnozstvo, width=5)
        self.vstup_mnozstvo.insert(0, "1")
        self.vstup_mnozstvo.pack(side=tk.LEFT, padx=5)

        btn_pridaj_do_kosika = tk.Button(frame_mnozstvo, text="➕ Pridať do objednávky",
                                         command=self.akcia_pridaj_do_kosika)
        btn_pridaj_do_kosika.pack(side=tk.RIGHT)

        tk.Label(frame_lava, text="Zoznam kníh v objednávke:").pack(anchor="w", pady=(10, 0))
        self.list_kosik = tk.Listbox(frame_lava, height=4, bg="#f9f9f9")
        self.list_kosik.pack(fill=tk.X, pady=2)

        frame_doba = tk.Frame(frame_lava)
        frame_doba.pack(fill=tk.X, pady=(10, 2))
        tk.Label(frame_doba, text="Dĺžka výpožičky (dni, max 180):").pack(side=tk.LEFT)
        self.vstup_dni = tk.Entry(frame_doba, width=5)
        self.vstup_dni.insert(0, "30")
        self.vstup_dni.pack(side=tk.LEFT, padx=5)

        btn_objednaj = tk.Button(frame_lava, text="📥 Uzavrieť a odoslať objednávku",
                                 command=self.akcia_vytvor_objednavku, bg="#4CAF50", fg="white")
        btn_objednaj.pack(fill=tk.X, pady=10)

        frame_prava = tk.LabelFrame(self.tab_objednavky, text="Poradovník čakajúcich objednávok", padx=10, pady=10)
        frame_prava.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.fronta_gui = tk.Listbox(frame_prava, font=("Arial", 10))
        self.fronta_gui.pack(fill=tk.BOTH, expand=True, pady=5)
        btn_vybav = tk.Button(frame_prava, text="⚙️ Vybaviť prvú objednávku v poradí",
                              command=self.akcia_vybav_objednavku, bg="#2196F3", fg="white")
        btn_vybav.pack(fill=tk.X, pady=5)

    def vytvor_panel_karta(self):
        frame_top = tk.Frame(self.tab_karta, pady=10, padx=10)
        frame_top.pack(fill=tk.X)
        tk.Label(frame_top, text="Zadaj členské číslo:").pack(side=tk.LEFT)
        self.vstup_hladaj_clena = tk.Entry(frame_top)
        self.vstup_hladaj_clena.pack(side=tk.LEFT, padx=10)
        btn_hladaj_clena = tk.Button(frame_top, text="Načítať profil", command=self.akcia_nacitaj_profil)
        btn_hladaj_clena.pack(side=tk.LEFT)
        self.lbl_info_clena = tk.Label(self.tab_karta, text="Žiadny čitateľ nie je načítaný.",
                                       font=("Arial", 12, "bold"))
        self.lbl_info_clena.pack(pady=5)

        frame_obj = tk.LabelFrame(self.tab_karta, text="História objednávok", padx=10, pady=5)
        frame_obj.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self.list_karta_obj = tk.Listbox(frame_obj)
        self.list_karta_obj.pack(fill=tk.BOTH, expand=True, pady=5)

        frame_btns = tk.Frame(frame_obj)
        frame_btns.pack(fill=tk.X)
        btn_detail = tk.Button(frame_btns, text="🔍 Zobraziť detail vybranej objednávky",
                               command=self.akcia_detail_objednavky)
        btn_detail.pack(side=tk.LEFT, padx=5)
        btn_zrus_objednavku = tk.Button(frame_btns, text="🗑 Zrušiť vybranú objednávku",
                                        command=self.akcia_zmaz_objednavku, bg="#ff6666", fg="white")
        btn_zrus_objednavku.pack(side=tk.RIGHT, padx=5)

        frame_knihy = tk.LabelFrame(self.tab_karta, text="Aktuálne zapožičané knihy", padx=10, pady=5)
        frame_knihy.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        cols = ("Kniha", "Autor", "Počet kusov")
        self.tabulka_pozicane = ttk.Treeview(frame_knihy, columns=cols, show="headings", height=5)
        for col in cols: self.tabulka_pozicane.heading(col, text=col)
        self.tabulka_pozicane.pack(fill=tk.BOTH, expand=True)

    def akcia_zmaz_knihu(self):
        vyber = self.tabulka_knihy.selection()
        if not vyber: return messagebox.showwarning("Upozornenie", "Nevybral si žiadnu knihu v tabuľke.")
        hodnoty = self.tabulka_knihy.item(vyber[0])['values']

        kniha = self.kniznica.najdi_presnu_knihu(hodnoty[0], hodnoty[1], hodnoty[2])
        if kniha:
            pocet = self.kniznica.knihy_sklad[kniha]
            del self.kniznica.knihy_sklad[kniha]
            self.kniznica.zaznamenaj_akciu("VYMAZ_KNIHU", (kniha, pocet))
            self.aktualizuj_vsetky_pohlady()
            messagebox.showinfo("Zmazané", "Kniha bola úplne odstránená z databázy.")

    def akcia_zmaz_pouzivatela(self):
        vyber = self.tabulka_pouz.selection()
        if not vyber: return messagebox.showwarning("Upozornenie", "Nevybral si žiadneho čitateľa.")
        hodnoty = self.tabulka_pouz.item(vyber[0])['values']

        clenske = int(hodnoty[0])
        pouzivatel = self.kniznica.najdi_pouzivatela(clenske)
        if pouzivatel:
            historia = self.kniznica.historia_objednavok.get(clenske, [])
            for i in range(len(self.kniznica.pouzivatelia)):
                if self.kniznica.pouzivatelia[i].clenske_cislo == clenske:
                    del self.kniznica.pouzivatelia[i]
                    break
            if clenske in self.kniznica.historia_objednavok:
                del self.kniznica.historia_objednavok[clenske]

            self.kniznica.zaznamenaj_akciu("VYMAZ_POUZIVATELA", (pouzivatel, historia))
            self.aktualizuj_vsetky_pohlady()
            messagebox.showinfo("Zmazané", "Čitateľ bol odstránený.")

    def akcia_zmaz_objednavku(self):
        vyber = self.list_karta_obj.curselection()
        if not vyber: return messagebox.showwarning("Upozornenie", "Nevybral si objednávku.")

        clenske = int(self.vstup_hladaj_clena.get().strip())
        zoznam = list(reversed(self.kniznica.historia_objednavok[clenske]))
        obj = zoznam[vyber[0]]

        odstranena = self.kniznica.cakajuce_objednavky.odstran_podla_kodu(obj.kod)

        if odstranena:
            obj.stav = "Zrušená"
            self.aktualizuj_vsetky_pohlady()
            self.akcia_nacitaj_profil()
            messagebox.showinfo("Úspech", f"Objednávka {obj.kod} bola zrušená a odstránená z poradovníka.")
        else:
            messagebox.showerror("Chyba",
                                 "Objednávka už bola vybavená alebo sa nenachádza v poradovníku, nemôžeš ju zrušiť.")

    def akcia_pridaj_knihu(self):
        nazov, autor, zaner = self.vstup_nazov.get().strip(), self.vstup_autor.get().strip(), self.vstup_zaner.get().strip()
        try:
            pocet = int(self.vstup_pocet.get())
        except:
            return messagebox.showerror("Chyba", "Zadaj číslo.")
        if nazov and autor and zaner and pocet > 0:
            k = self.kniznica.pridaj_knihu(nazov, autor, zaner, pocet)
            self.kniznica.zaznamenaj_akciu("PRIDANIE_KNIHY", (k, pocet))
            self.vstup_nazov.delete(0, tk.END)
            self.aktualizuj_vsetky_pohlady()

    def akcia_registruj(self):
        meno, priez, tel = self.vstup_meno.get().strip(), self.vstup_priez.get().strip(), self.vstup_tel.get().strip()
        if meno and priez and tel:
            p = self.kniznica.registruj_pouzivatela(meno, priez, tel)
            self.kniznica.zaznamenaj_akciu("PRIDANIE_POUZIVATELA", p)
            self.aktualizuj_vsetky_pohlady()
            messagebox.showinfo("Úspech", f"Číslo: {p.clenske_cislo}")

    def akcia_pridaj_do_kosika(self):
        vybrane = self.zoznam_knih_gui.curselection()
        if not vybrane: return messagebox.showwarning("Upozornenie", "Nevybral si knihu.")
        try:
            pocet = int(self.vstup_mnozstvo.get())
        except:
            return messagebox.showerror("Chyba", "Množstvo musí byť číslo.")
        if pocet <= 0: return messagebox.showerror("Chyba", "Množstvo aspoň 1.")

        kniha = list(self.kniznica.knihy_sklad.keys())[vybrane[0]]
        if kniha in self.docasny_kosik:
            self.docasny_kosik[kniha] += pocet
        else:
            self.docasny_kosik[kniha] = pocet

        self.list_kosik.delete(0, tk.END)
        for k, p in self.docasny_kosik.items(): self.list_kosik.insert(tk.END, f"{k.nazov} - {p} ks")

    def akcia_vytvor_objednavku(self):
        try:
            clenske, dni = int(self.vstup_clenske.get().strip()), int(self.vstup_dni.get().strip())
        except:
            return messagebox.showerror("Chyba", "Zadaj správne čísla.")

        if not (0 < dni <= 180): return messagebox.showerror("Chyba", "Max 180 dní!")
        pouzivatel = self.kniznica.najdi_pouzivatela(clenske)
        if not pouzivatel: return messagebox.showerror("Chyba", "Člen neexistuje.")
        if not self.docasny_kosik: return messagebox.showwarning("Upozornenie", "Košík je prázdny.")

        obj = self.kniznica.vytvor_objednavku(clenske, self.docasny_kosik.copy(), dni)
        self.docasny_kosik.clear()
        self.list_kosik.delete(0, tk.END)
        self.aktualizuj_vsetky_pohlady()
        messagebox.showinfo("Úspech", f"Objednávka {obj.kod} odoslaná.")

    def akcia_vybav_objednavku(self):
        objednavka = self.kniznica.cakajuce_objednavky.dequeue()
        if objednavka is None: return messagebox.showinfo("Info", "Poradovník je prázdny.")

        pouzivatel = self.kniznica.najdi_pouzivatela(objednavka.clenske_cislo)
        sprava = f"Spracovaná objednávka {objednavka.kod}\n\n"

        for kniha, pozadovane in objednavka.polozky.items():
            if kniha not in self.kniznica.knihy_sklad: self.kniznica.knihy_sklad[kniha] = 0

            sklad = self.kniznica.knihy_sklad[kniha]
            if sklad >= pozadovane:
                self.kniznica.knihy_sklad[kniha] -= pozadovane
                if self.kniznica.knihy_sklad[kniha] == 0: kniha.dostupna = False

                if kniha in pouzivatel.pozicane_knihy:
                    pouzivatel.pozicane_knihy[kniha] += pozadovane
                else:
                    pouzivatel.pozicane_knihy[kniha] = pozadovane
                sprava += f"✅ Vydané: {kniha.nazov} ({pozadovane} ks)\n"
            else:
                sprava += f"❌ Nedostupné: {kniha.nazov}\n"

        objednavka.stav = "Vybavená"
        self.aktualizuj_vsetky_pohlady()
        if self.vstup_hladaj_clena.get() == str(pouzivatel.clenske_cislo): self.akcia_nacitaj_profil()
        messagebox.showinfo("Vybavené", sprava)

    def akcia_nacitaj_profil(self):
        try:
            clenske = int(self.vstup_hladaj_clena.get().strip())
        except:
            return messagebox.showerror("Chyba", "Zadaj číslo.")
        p = self.kniznica.najdi_pouzivatela(clenske)
        if not p: return self.lbl_info_clena.config(text="Zákazník nenájdený.")

        self.lbl_info_clena.config(text=f"Čitateľ: {p.meno} {p.priezvisko} | Tel: {p.kontakt}")
        self.list_karta_obj.delete(0, tk.END)
        for obj in reversed(self.kniznica.historia_objednavok.get(clenske, [])):
            self.list_karta_obj.insert(tk.END, f"Objednávka: {obj.kod} | Stav: {obj.stav} | Doba: {obj.doba_dni} dní")

        for i in self.tabulka_pozicane.get_children(): self.tabulka_pozicane.delete(i)
        for k, pocet in p.pozicane_knihy.items():
            self.tabulka_pozicane.insert("", tk.END, values=(k.nazov, k.autor, pocet))

    def akcia_detail_objednavky(self):
        vyber = self.list_karta_obj.curselection()
        if not vyber: return messagebox.showwarning("Upozornenie", "Nevybral si objednávku.")
        clenske = int(self.vstup_hladaj_clena.get().strip())
        obj = list(reversed(self.kniznica.historia_objednavok[clenske]))[vyber[0]]
        obsah = f"Kód: {obj.kod}\nStav: {obj.stav}\nDoba: {obj.doba_dni} dní\n\nObsah:\n"
        for k, p in obj.polozky.items(): obsah += f"- {k.nazov} ({p} ks)\n"
        messagebox.showinfo(f"Detail {obj.kod}", obsah)

    def akcia_undo(self):
        if self.kniznica.undo(): self.aktualizuj_vsetky_pohlady()

    def akcia_redo(self):
        if self.kniznica.redo(): self.aktualizuj_vsetky_pohlady()

    def aktualizuj_vsetky_pohlady(self):
        for i in self.tabulka_knihy.get_children(): self.tabulka_knihy.delete(i)
        for k, p in self.kniznica.knihy_sklad.items():
            self.tabulka_knihy.insert("", tk.END,
                                      values=(k.nazov, k.autor, k.zaner, p, "Dostupná" if k.dostupna else "Nie"))

        for i in self.tabulka_pouz.get_children(): self.tabulka_pouz.delete(i)
        for p in self.kniznica.pouzivatelia:
            self.tabulka_pouz.insert("", tk.END, values=(p.clenske_cislo, p.meno, p.priezvisko, p.kontakt))

        self.zoznam_knih_gui.delete(0, tk.END)
        for k, p in self.kniznica.knihy_sklad.items():
            self.zoznam_knih_gui.insert(tk.END, f"{k.nazov} (Na sklade: {p} ks)")

        self.fronta_gui.delete(0, tk.END)
        aktualny = self.kniznica.cakajuce_objednavky.front
        poradie = 1
        while aktualny is not None:
            o = aktualny.data
            self.fronta_gui.insert(tk.END,
                                   f"{poradie}. Objednávka {o.kod} od člena {o.clenske_cislo} (Výpožička na {o.doba_dni} dní)")
            aktualny = aktualny.next
            poradie += 1


if __name__ == "__main__":
    root = tk.Tk()
    app = KniznicaGUI(root)
    root.mainloop()