class Pile:
    def __init__(self):
        self.tab = []

    def pile_vide(self):
        return self.tab == []

    def empiler(self, v):
        self.tab.append(v)

    def depiler(self): # on ne dépile que si la pile n'est pas vide
        if not self.pile_vide():
            self.tab.pop()

    def sommet(self):
        if not self.pile_vide(): # que si la pile n'est pas vide
            return self.tab[len(self.tab)-1]
        else:
            return None

    def affiche_pile(self):
        print("-------")
        i=len(self.tab)-1
        while i>=0:
            print(self.tab[i])
            i-=1        

P1=Pile()
NB=[1,2,5,6,9,11,12,15,18]
for i in range(len(NB)):
   P1.empiler(NB[i])

#P1.affiche_pile()

Pprov = Pile()
val=7
while not P1.pile_vide() and P1.sommet()>val:
    Pprov.empiler(P1.sommet())
    P1.depiler()
P1.empiler(val)
while not Pprov.pile_vide():
    P1.empiler(Pprov.sommet())
    Pprov.depiler()

pol=Pile()
a=int(input("Entrez un chiffre entre 0 et 9 : "))
while not a<9 or a<0:
    print("On a dit un chiffre entre 0 et 9")
    a=int(input("Entrez un chiffre entre 0 et 9 : "))
pol.empiler(a)
pol.affiche_pile()