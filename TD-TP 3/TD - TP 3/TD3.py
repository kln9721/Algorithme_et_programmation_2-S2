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


def operateur(op):
    if op == '+' or op=='-' or op=='*' or op=='/' :
        return True
    else:
        return False
    
def calcul(op, op1, op2):
    if op=='+':
        return op1 + op2
    elif op=='-':
        return op1 - op2
    elif op=='*':
        return op1 * op2
    elif op=='/':
        return op1 / op2
    else:
        return None

exp=input("Entrez une expression polonaise :")
for i in range(0,len(exp)):
    P=Pile()
    if not operateur(exp[i]):
        P.empiler(int(exp[i]))
    else:
        op2=P.sommet()
        P.depiler()
        op1=P.sommet()
        P.depiler()
        P.empiler(calcul(exp[i],op1,op2))
       
print(exp,'=',P.sommet())