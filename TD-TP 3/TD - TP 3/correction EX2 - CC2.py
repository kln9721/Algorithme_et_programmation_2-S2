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
P2=Pile()
P3=Pile()

tab=[1,3,5,6,7,10,11,14,15]

for i in range(0,len(tab)):
    P1.empiler(tab[i])
    
while not P1.pile_vide():
    if P1.sommet ()%2==0:
        P3.empiler(P1.sommet())
    else:
        P2.empiler(P1.sommet())
    P1.depiler()
while not P2.pile_vide():
    P1.empiler(P2.sommet())
    P2.depiler()
    
while not P3.pile_vide():
    P2.empiler(P3.sommet())
    P3.depiler()
    
print("Piles finales")
P1.affiche_pile()
P2.affiche_pile()
P3.affiche_pile()