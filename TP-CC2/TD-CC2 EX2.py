class File:
    def __init__(self):
        self.tab = []

    def file_vide(self):
        return self.tab == []

    def enfiler(self, v):
        self.tab.append(v)

    def defiler(self): # on ne défile que si la file n'est pas vide
        if not self.file_vide():
            self.tab.pop(0)

    def tete(self):
        if not self.file_vide(): # que si la file n'est pas vide
            return self.tab[0]
        else:
            return None

    def affiche_file(self):
        print("-------")
        for i in range(len(self.tab)):
            print(self.tab[len(self.tab)-i-1],' ',end='')
        print()

F1=File()
F2=File()
F3=File()

def additionFile(f1,f2):
    fres=File()
    while f1.file_vide() != True and f2.file_vide() != True :
        if f1.tete() > f2.tete():
            fres.enfiler(f1.tete())
            f1.defiler()
        else:
            fres.enfiler(f2.tete())
            f2.defiler()
    while not f1.file_vide():
        fres.enfiler(f1.tete())
        f1.defiler()
    while not f2.file_vide():
        fres.enfiler(f2.tete())
        f2.defiler() 
    return fres

T1=[1,4,6,7,9,13,24]
T2=[3,4,8,9,10,23,45,56]

T1.reverse()
T2.reverse()

for i in range(len(T1)):
    F1.enfiler(T1[i])

for i in range(len(T2)):
    F2.enfiler(T2[i])

F1.affiche_file()
F2.affiche_file()

F3=additionFile(F1,F2)
F3.affiche_file()
