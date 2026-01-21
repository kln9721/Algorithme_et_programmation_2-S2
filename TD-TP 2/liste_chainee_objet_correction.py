class Maillon:
   def __init__(self,v):
      self.val = v
      self.suiv = None # Pas de maillon suivant

class ListeC:
    def __init__(self):
        self.tete = None # Liste vide

    def longueur(self):
        mcour=self.tete
        compteur=0
        while mcour!=None:
            compteur+=1
            mcour=mcour.suiv
        return compteur

    def ieme(self,i):
        if 1<=i and i<=self.longueur():
            mcour=self.tete
            j=1
            while j<i :
                j+=1
                mcour=mcour.suiv
            return mcour.val
        else:
            return None

    def inserer(self,i,val):
        mn=Maillon(val)
        if i==1 and self.longueur()==0:
            self.tete=mn
        elif 1<=i and i<=self.longueur()+1:
            mcour=self.tete
            pred=mcour
            compteur=1
            while compteur<i :
                pred=mcour
                mcour=mcour.suiv
                compteur+=1
            pred.suiv=mn
            mn.suiv=mcour

    def supprimer(self,i):
        if 1<=i and i<=self.longueur():
            mcour=self.tete
            pred=mcour
            compteur=1
            while compteur<i :
                pred=mcour
                mcour=mcour.suiv
                compteur+=1
            pred.suiv=mcour.suiv
    def affiche(self):
        mcour=self.tete
        while mcour!=None:
            print("[",mcour.val,"]-->", end='')
            mcour=mcour.suiv
        print("None")


# Programme principale
L1 = ListeC()

# Partie identique quelle que soit
# l'implémentation contigüe ou chaînée
L1.inserer(1,"toto")
L1.affiche()
L1.inserer(2,"titi")
L1.affiche()
L1.inserer(3,"tata")
L1.affiche()
L1.inserer(2,"lulu")
L1.affiche()
print("longueur(L1)=",L1.longueur())
L1.supprimer(2)
L1.affiche()
print("longueur(L1)=",L1.longueur())
print("2ème élément : ",L1.ieme(2))
print("4ème élément : ",L1.ieme(4))