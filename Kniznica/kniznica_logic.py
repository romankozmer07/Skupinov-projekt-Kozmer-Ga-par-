import random
from models import Kniha, Pouzivatel, Objednavka
from data_structures import Queue, Stack


class Kniznica:
    def __init__(self):
        self.knihy_sklad = {}
        self.pouzivatelia = []
        self.historia_objednavok = {}

        self.cakajuce_objednavky = Queue()
        self.undo_stack = Stack()
        self.redo_stack = Stack()

    def generuj_clenske_cislo(self):
        while True:
            cislo = random.randrange(10000, 100000)
            existuje = False
            for p in self.pouzivatelia:
                if p.clenske_cislo == cislo:
                    existuje = True
                    break
            if not existuje:
                return cislo

    def generuj_kod_objednavky(self):
        znaky = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
        kod = ""
        for i in range(6):
            index = random.randrange(0, len(znaky))
            kod += znaky[index]
        return kod

    def najdi_presnu_knihu(self, nazov, autor, zaner):
        for kniha in self.knihy_sklad:
            if kniha.nazov == nazov and kniha.autor == autor and kniha.zaner == zaner:
                return kniha
        return None

    def najdi_pouzivatela(self, clenske_cislo):
        for p in self.pouzivatelia:
            if p.clenske_cislo == clenske_cislo:
                return p
        return None

    def vyhladaj_knihy(self, text):
        vysledky = []
        text_lower = text.lower()
        for kniha in self.knihy_sklad:
            if (text_lower in kniha.nazov.lower() or
                    text_lower in kniha.autor.lower() or
                    text_lower in kniha.zaner.lower()):
                vysledky.append(kniha)
        return vysledky

    def pridaj_knihu(self, nazov, autor, zaner, pocet):
        kniha = self.najdi_presnu_knihu(nazov, autor, zaner)
        if kniha is None:
            kniha = Kniha(nazov, autor, zaner)
            self.knihy_sklad[kniha] = pocet
        else:
            self.knihy_sklad[kniha] += pocet
        kniha.dostupna = self.knihy_sklad[kniha] > 0
        return kniha

    def registruj_pouzivatela(self, meno, priezvisko, kontakt):
        clenske = self.generuj_clenske_cislo()
        novy_pouzivatel = Pouzivatel(meno, priezvisko, clenske, kontakt)
        self.pouzivatelia.append(novy_pouzivatel)
        self.historia_objednavok[clenske] = []
        return novy_pouzivatel

    def vytvor_objednavku(self, clenske_cislo, polozky_dict, doba_dni):
        kod = self.generuj_kod_objednavky()
        objednavka = Objednavka(kod, clenske_cislo, polozky_dict, doba_dni)
        self.cakajuce_objednavky.enqueue(objednavka)
        self.historia_objednavok[clenske_cislo].append(objednavka)
        return objednavka

    def zaznamenaj_akciu(self, typ_akcie, data):
        self.undo_stack.push((typ_akcie, data))
        self.redo_stack = Stack()

    def undo(self):
        akcia = self.undo_stack.pop()
        if akcia is None: return False
        typ, data = akcia

        if typ == "PRIDANIE_KNIHY":
            kniha, pocet = data
            self.knihy_sklad[kniha] -= pocet
            if self.knihy_sklad[kniha] <= 0:
                del self.knihy_sklad[kniha]
            else:
                kniha.dostupna = True

        elif typ == "VYMAZ_KNIHU":
            kniha, pocet = data
            self.knihy_sklad[kniha] = pocet

        elif typ == "PRIDANIE_POUZIVATELA":
            pouzivatel = data
            for i in range(len(self.pouzivatelia)):
                if self.pouzivatelia[i].clenske_cislo == pouzivatel.clenske_cislo:
                    del self.pouzivatelia[i]
                    break
            if pouzivatel.clenske_cislo in self.historia_objednavok:
                del self.historia_objednavok[pouzivatel.clenske_cislo]

        elif typ == "VYMAZ_POUZIVATELA":
            pouzivatel, historia = data
            self.pouzivatelia.append(pouzivatel)
            self.historia_objednavok[pouzivatel.clenske_cislo] = historia

        self.redo_stack.push((typ, data))
        return True

    def redo(self):
        akcia = self.redo_stack.pop()
        if akcia is None: return False
        typ, data = akcia

        if typ == "PRIDANIE_KNIHY":
            kniha, pocet = data
            if kniha not in self.knihy_sklad:
                self.knihy_sklad[kniha] = pocet
            else:
                self.knihy_sklad[kniha] += pocet

        elif typ == "VYMAZ_KNIHU":
            kniha, pocet = data
            if kniha in self.knihy_sklad:
                del self.knihy_sklad[kniha]

        elif typ == "PRIDANIE_POUZIVATELA":
            pouzivatel = data
            self.pouzivatelia.append(pouzivatel)
            self.historia_objednavok[pouzivatel.clenske_cislo] = []

        elif typ == "VYMAZ_POUZIVATELA":
            pouzivatel, historia = data
            for i in range(len(self.pouzivatelia)):
                if self.pouzivatelia[i].clenske_cislo == pouzivatel.clenske_cislo:
                    del self.pouzivatelia[i]
                    break
            if pouzivatel.clenske_cislo in self.historia_objednavok:
                del self.historia_objednavok[pouzivatel.clenske_cislo]

        self.undo_stack.push((typ, data))
        return True