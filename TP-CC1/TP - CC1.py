from math import *
abscisse = 0
ordonnee = 0

class Point:
    def __init__(self,abs,ord):
        self.abscisse = abs
        self.ordonnee = ord
        
    def affiche(self):
        print(f"{self.abscisse},{self.ordonnee}")
        
    def EgaliteP(self,i):
        if i.abscisse ==self.abscisse and i.ordonnee == self.ordonnee:
            print("Les points Ptcc1 et Ptcc2 sont egaux !") 
        else:
            print("Les points Ptcc1 et Ptcc2 sont différents !")
    
    def distance(self,pt):
        return sqrt((self.abscisse - pt.abscisse)**2 + (self.ordonnee - pt.ordonnee)**2)
    
rayon = 0
centre = 0

class Cercle :
    def __init__(self,cte,r):
        self.centre = cte
        self.rayon = r
        
    def Egalite(self,c):  
        if c.rayon == self.rayon :
            print("Les cercles cc1 et cc2 sont egaux !")
        else:
            print("Les cercles cc1 et cc2 sont différents !")
   
    def Inclusion(self,c):
        if self.centre.EgaliteP(c.centre) and self.rayon <= c.rayon:
            print("cc1 est inclus dans cc2 !")
        else:
            print("cc1 n'est pas inclus dans cc2 !")
            
    def Tangente(self,c):
        if self.centre.distance(c.centre)==self.rayon+c.rayon or self.centre.distance(c.centre)
        
Ptcc1=Point(2,6)
Ptcc2=Point(2,6)
cc1=Cercle(Ptcc1,12)
cc2=Cercle(Ptcc2,12)