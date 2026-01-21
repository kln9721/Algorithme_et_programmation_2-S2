import random
import string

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


def generate_random_letter():
    # Génère aléatoirement une lettre minuscule
    return random.choice(string.ascii_lowercase)
def voyelle(c):
    if c=='a' or c=='e' or c=='i' or c=='o' or c=='u' or c=='y':
        return True
    else:
        return False

Finitial=File()
Fpair=File()
Fimpair=File()

for i in range(30):
    Finitial.enfiler(generate_random_letter())

Finitial.affiche_file()