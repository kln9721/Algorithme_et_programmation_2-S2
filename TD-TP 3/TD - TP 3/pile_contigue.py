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
'''NB=[1,2,5,6,9,11,12,15,18]
for i in range(len(NB)):
   P1.empiler(NB[i])

P1.affiche_pile()'''