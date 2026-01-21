class pile:
    def __init__(self):
        self.tab = []
    def pile_vide(self):
        return self.tab == []
    def empiler(self,v):
        self.tab.append(v)
    def depiler(self):
        if not self.pile_vide():
            self.tab.pop()
    def sommet(self):
        if not self.pile_vide():
            return self.tab
        
class pileC:
    def __init__(self):
        self.tete=None 
    
    def pile_vide(self):
        self.tete==None:
            return True
        else:
            return False    
    
    def empiler(self,v):
        if self.pile_vide():
            self.tete=Maillon()
            self.tete.val = v
        else:
            m=Maillon()
            m.val
            m.suiv=self.tete
            self.tete=m
    def depiler(self):
        if self.pile_vide()==False:
            self.tete=self.tete.suiv
    def sommet(self):
            return self.tete.val
        else:
            return None
        
        
        
P1=pileC()
P2=pileC()
P3=pileC()
NB=[1,2,5,6,9,11,12,15,18]
for i in range(len(NB)):
    P1.empiler(NB[i])
    
P1.affiche_pile()