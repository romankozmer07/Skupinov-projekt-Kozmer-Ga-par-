class Kniha:
    def __init__(self, nazov, autor, zaner):
        self.nazov = nazov
        self.autor = autor
        self.zaner = zaner
        self.dostupna = True

class Pouzivatel:
    def __init__(self, meno, priezvisko, clenske_cislo, kontakt):
        self.meno = meno
        self.priezvisko = priezvisko
        self.clenske_cislo = clenske_cislo
        self.kontakt = kontakt
        self.pozicane_knihy = {} 

class Objednavka:
    def __init__(self, kod, clenske_cislo, polozky, doba_dni):
        self.kod = kod
        self.clenske_cislo = clenske_cislo
        self.polozky = polozky  
        self.doba_dni = doba_dni 
        self.stav = "Čaká na vybavenie"