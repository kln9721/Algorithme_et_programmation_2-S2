###TD TP 1 hunel

#EX 1

'''class Compte :
    
    numero = ""
    solde = 0
    
    def __init__(self,num,sld):
        self.numero = num
        self.solde = sld
        
    def crediter(self,montant_ajouter):
        self.solde+=montant_ajouter
        
    def debiter(self,montant_retrait):
        if self.solde>montant_retrait:
            self.solde-=montant_retrait
        else:
            print("Opération impossible, solde trop bas.")
    
    def affiche(self):
        print("Compte n° :",self.numero, "; Solde = ",self.solde)
        
            
C1=Compte("12345",100)
C2=Compte("67890",1000)'''
            
   

#EX 2

'''class Complexe:
    reel=0
    imaginaire=0
    
    def __init__(self,r,i):
        self.reel=r
        self.imaginaire=i
        
    def affiche(self):
        if self.imaginaire<0:
            print(f"{self.reel}-{self.imaginaire}i")
        else:
            print(f"{self.reel}+{self.imaginaire}i")
            
    def somme(self,c):
        cres=Complexe(self.reel+c.reel,self.imaginaire+c.imaginaire)
        return cres
    
    def produit(self,k):
        cres=Complexe(self.reel*k,self.imaginaire*k)
        return cres
    
    def produitC(self,c):
        cres=Complexe(self.reel*c.reel,self.imaginaire*c.imaginaire)
        return cres
    
    def quotient(self,k):
        cres=Complexe(self.reel/k,self.imaginaire/k)
        return cres
    
    def conjugue(self):
        
        
        
    def module(self):
        
        

C1=Complexe(1,3)
C2=Complexe(1,3)'''

#EX 3

'''class Rectangle:
    longueur = 0
    largeur = 0
    
    def __init__(self,long,large):
        self.longueur = long
        self.largeur = large
        
    def Perimetre(self):
        p=self.longueur + self.largeur
        rp=p*2
        return rp
        
    def Aire(self):
        a=self.longueur*self.largeur
        return a
    
    def EstCarre(self):
        if self.longueur==self.largeur:
            print("C'est un carré")
        else:
            print("C'est un rectangle")
        
    
    def AfficherRectangle(self):
        if self.longueur==self.largeur:
            print(f"Longueur :[{self.longueur}] - Largeur : [{self.largeur}] - Aire : [{Rectangle.Aire(self)}] Il s'agit d'un carré")
        else:
            print(f"Longueur :[{self.longueur}] - Largeur : [{self.largeur}] - Aire : [{Rectangle.Aire(self)}] Il ne s'agit pas d'un carré")

R1=Rectangle(10,9)
R2=Rectangle(10,10)'''

###EX 4

class Etudiant:
    def __init__(self,num,nm,pr,nCC,nTP):
        self.numero = num
        self.nom = nm
        self.prenom = pr
        self.noteCC = nCC
        self.noteTP = nTP
        self.moyenne = 0
        
    def Affiche(self):
        print(f"{self.numero} {self.nom} {self.prenom} CC={self.noteCC} TP={self.noteTP} Moyenne={self.moyenne}")
        
    def CalMoyenne(self):
        self.moyenne = (2*self.noteCC+self.noteTP)/3
    
et1=Etudiant("22334455", "TOTO","Pipo",12,16)
et1.Affiche()
print(f"Moyenne de {et1.numero}={et1.moyenne}")
et1.CalMoyenne()
print(f"Moyenne de {et1.numero}={et1.moyenne}")