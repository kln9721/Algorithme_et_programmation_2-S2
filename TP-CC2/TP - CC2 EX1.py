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
            
import random

P1=Pile()
P2=Pile()
P3=Pile()

def composePile(p1,p2):
    pres=Pile()
    while p1.pile_vide() !=True and p2.pile_vide() != True:
        rnd = random.randint(1,2)
        if rnd == 1:
            pres.empiler(p1.sommet())
            p1.depiler
        else:
            pres.empiler(p2.sommet())
            p2.depiler()
    while not p1.pile_vide():
        pres.empiler(p1.sommet())
        p1.depiler()
    while not p2.pile_vide():
        pres.empiler(p2.sommet())
        p1.depiler()
    return pres

T1=[1,4,6,7,9,13,24]
T2=[3,4,8,9,10,23,45,56]

for i in range(len(T1)):
    P1.empiler(T1[i])

for i in range(len(T2)):
    P2.empiler(T2[i])


P1.affiche_pile()
P2.affiche_pile()

P3=composePile(P1,P2)

P3.affiche_pile()
