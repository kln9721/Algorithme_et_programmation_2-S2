class Maillon:
   def __init__(self,v):
      self.val = v
      self.suiv = None # Pas de maillon suivant

class Deque:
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
        elif i==1:
            mn.suiv=self.tete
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

    def endequer(self,sens,v):
        if sens=="gauche":
            self.inserer(1,v)
        else:
            self.inserer(self.longueur()+1,v)

    def dedequer(self,sens):
        if sens=="gauche":
            self.supprimer(1)
        else:
            self.supprimer(self.longueur())

    def extremite(self,sens):
        if sens=="gauche":
            return self.ieme(1)
        else:
            return self.ieme(self.longueur())
    
    def texte_palyndrome(self,tp):
        d1=Deque()
        liste_phrase=[c for c in tp ]
        for i in range(len(liste_phrase)):
            if liste_phrase[i]!='':
                d1.endequer("droite",liste_phrase[i])
            elif liste_phrase[i]=='':
            
            i+=1
        d1.affiche()
    
    def palyndrome(self,D):
        while D.extremite("gauche")==D.extremite("droite") :
            D.dedequer("gauche")
            D.dedequer("droite")
            if D.longueur()==0:
                print("c'est un palyndrome")
            else:
                print("ce n'est pas un palyndrome")
            
            
              
# Programme principale
d = Deque()

# Partie identique quelle que soit
# l'implémentation contigüe ou chaînée
'''D1.endequer("gauche","toto")
D1.endequer("droit","titi")
D1.endequer("gauche","tutu")
D1.affiche()'''
d.palydrome("engage le jeu que je le gagne")