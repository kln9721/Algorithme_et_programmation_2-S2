class Maillon:
   def __init__(self):
      self.val = None
      self.suiv = None # Pas de maillon suivant

class PileC:
    def __init__(self):
      self.tete = None # Pile vide

    def pile_vide(self):
        if self.tete==None:
            return True
        else:
            return False

    def empiler(self,v):
        if self.pile_vide():  # le cas où la pile est vide
            self.tete=Maillon()
            self.tete.val=v
        else: # cas où la pile n'est pas vide je crée un maillon et il devient la nouvelle tête
            m=Maillon()
            m.val=v
            m.suiv=self.tete
            self.tete=m

    def depiler(self):
        if self.pile_vide()==False: # on ne dépile que si la pile n'est pas vide
            self.tete=self.tete.suiv  # le suivant de la liste devient la tête de la pile

    def sommet(self):
        if self.pile_vide()==False: # que si la pile n'est pas vide
            return self.tete.val
        else:
            return None


    def affiche_pile(self):
        print("-------")
        m=self.tete
        while m!=None:
            print(m.val)
            m=m.suiv

P1=PileC()
NB=[1,2,5,6,9,11,12,15,18]
for i in range(len(NB)):
   P1.empiler(NB[i])

#P1.affiche_pile()

P2=PileC()
P3=PileC()

while P1.pile_vide() != True:
    P3.empiler(P1.sommet())
    P1.depiler()
while P3.pile_vide() != True:
    if P3.sommet()%2==0:
        P2.empiler(P3.sommet())
    else:
        P1.empiler(P3.sommet())
    P3.depiler()
if P3.pile_vide()==True:
    print("P3 est vide")    
P1.affiche_pile()
P2.affiche_pile()
P3.affiche_pile()