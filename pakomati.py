
class Sutijums:
    def __init__(self,adresats,svars,izmers):
        self.adresats=adresats
        if svars < 0:
            raise ValueError("Svars nevar būt negatīvs")
        self.svars=svars
        self.izmers=izmers
    def aprekinat_cenu(self):
        if self.izmers == 'S':
            return 2.00
        elif self.izmers == 'M':
            return 4.00
        elif self.izmers == 'L':
            return 6.00
        return 0
    def srt(self):
        return f"{self.__class__.__name__}, {self.adresats}, {self.svars}kg, izmers {self.izmers}, {self.aprekinat_cenu()}€"
        
#parasts sutijums
class ParastsSutijums(Sutijums):
    def __init__(self,adresats,svars,izmers):
        super().__init__(adresats,svars,izmers)
    def aprekinat_cenu(self):
        return super().aprekinat_cenu()

 #trausls sutijums   
class TrauslsSutijums(Sutijums):
    def __init__(self,adresats,svars,izmers,iepakojuma_maksa):
        super().__init__(adresats,svars,izmers)
        self.iepakojuma_maksa=iepakojuma_maksa
    
    def aprekinat_cenu(self):
       return super().aprekinat_cenu() + self.iepakojuma_maksa
    
#vertigs sutijums
class VertigsSutijums(Sutijums):
    def __init__(self,adresats,svars,izmers,vertiba):
        super().__init__(adresats,svars,izmers)
        self.vertiba=vertiba

    def aprekinat_cenu(self):
        return super().aprekinat_cenu() + self.vertiba
    
#pakomats
class Pakomats:
    def __init__(self):
        self.sutijumi = []

    def pievienot_sutijumu(self, sutijums):
        self.sutijumi.append(sutijums)

    def paradit_visus(self):
        for sutijums in self.sutijumi:
            print(sutijums)

    def aprekina_kopejo_cenu(self):
        return sum(i.aprekinat_cenu() for i in self.sutijumi)


pakomats = Pakomats()
#sutijumu izveide
s1 = ParastsSutijums("Jānis Bērziņš", 2.5, 'M')
s2 = TrauslsSutijums("Anna Kalniņa", 1.0, 'S', 2.0)
s3 = VertigsSutijums("Pēteris Ozols", 0.8, 'L', 300)
#sutijumu pievienosana pakomata
pakomats.pievienot_sutijumu(s1)
pakomats.pievienot_sutijumu(s2)
pakomats.pievienot_sutijumu(s3)

pakomats.paradit_visus()
print("Kopējā cena:", pakomats.aprekina_kopejo_cenu(), "€")


