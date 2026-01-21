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

FF=File()
print("La tête de la file est : ", FF.tete())
FF.enfiler(9)
FF.enfiler(2)
FF.enfiler(5)

FF.affiche_file()

FF.defiler()
FF.enfiler(7)
FF.affiche_file()

print("La file FF est-elle vide ? :", FF.file_vide())
print("La tête de la file est : ", FF.tete())

f=File()
a=[1,2,3,4,7,13,20,25]
for i in range(len(a)):
    f.enfiler(a[i])
f.affiche_file()
print(f.tete())
val=5
f.enfiler('F')
while f.tete()<=val:
    f.enfiler(f.tete())
    f.defiler()
f.enfiler(val)
while f.tete()!='F':
    f.enfiler(f.tete())
    f.defiler()
f.defiler()
f.affiche_file()