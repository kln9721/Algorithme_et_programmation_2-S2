#EXERCICE 1

'''class Maillon:
   def __init__(self,v):
      self.val = v
      self.suiv = None # Pas de maillon suivant
      self.pred = None # Pas de maillon précedent
      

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
                mcour=mcour.suiv
                compteur+=1
            mn.pred=mcour.pred
            mcour.suiv.pred=mn
            mn.suiv=mcour
            mcour.pred=mn

    def supprimer(self,i):
        if 1<=i and i<=self.longueur():
            mcour=self.tete
            pred=mcour
            compteur=1
            while compteur<i :
                mcour=mcour.suiv
                compteur+=1
            mcour.pred.suiv=mcour.suiv
            mcour.suiv.pred=mcour.pred
            
    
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
print("4ème élément : ",L1.ieme(4))'''

#EXERCICE 2

class Point:
    def __init__(self,abs,ord):
        self.abscisse = abs
        self.ordonnee = ord
        
    def affiche(self):
        print(f"{self.abscisse},{self.ordonnee}")
        
class Polygone:
    def __init__(self):
        pass
    
    def Triangle(self,P1,P2,P3):
        self.inserer(1,P1)
        self.inserer(2,P2)
        self.inserer(3,P3)
        
    def ajout_point(self,p):
        self.inserer(self.longueur()+1,p)
    
    def nb_point(self):
        return self.longueur()

    def ieme_segment(self,i):
        if 1 <= i and i < self.nb_point():
            return Segment(self.ieme(i),self.ieme(i+1))
        elif i==self.nb_point():
            return Segment(self.ieme(self.nb_point()),self.ieme(1))
    
    def longueur_segment(self):
        return sqrt((self.pdebut.abscisse - self.pfin.abscisse)**2+(self.pdebut.ordonnee - self.pfin.ordonnee)**2)

    def min_segment(self):
        segi = self.ieme_segment(1)
        min = segi.longueur_segment()
        pmin = 1
        for f in range(2,self.nb_point()+1):
            segi = self.ieme_segment(i)
            if segi.longueur_segment()<min:
                min = segi.longueur_segment()
                pmin = i
        if pmin > self.nb_point():
            return Segment(self.ieme(pmin),self.ieme(pmin+1))
        else:
            return Segment(self.ieme(pmin),self.ieme(1))
        
    def perimetre(self):
        p=o
        for i in range(1,self.nb_point()+1):
            segi=self.ieme_segment(i)
            p+=segi.longueur_segment()
        return p
        
print(Point(4,6))