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

expression=input("Entrez une expresion parenthésée :")

P=PileC()
def parenthese(exp):
    i=0
    while i < len(exp):
        if exp[i]=='(' or exp[i]=='[':
            P.empiler(exp[i])
            i+=1
        elif exp[i]==')':
            if P.sommet()=='(':
                P.depiler()
            else:
                return False 
        elif exp[i]==']':
            if P.sommet()=='[':
                P.depiler()
            else:
                return False
    if P.pile_vide():
        return True
    else:
        return False
if parenthese(expression):
    print(expression,"Est bien parenthésée")
else:
    print(expression,"est mal parenthésée")