class Maillon:
   def __init__(self):
      self.val = None
      self.suiv = None # Pas de maillon suivant
      self.pred=None #Pas de maillon précédent

class FileC:
    def __init__(self):
      self.tete = None # File vide
      self.queue = None # File vide

    def file_vide(self):
        if self.tete==None and self.queue==None:
            return True
        else:
            return False

    def enfiler(self,v):
        if self.file_vide():  # le cas où la file est vide
            self.queue=Maillon()
            self.queue.val=v
            self.tete=self.queue
        else: # cas où la pile n'est pas vide je crée un maillon et il devient la nouvelle tête
            m=Maillon()
            m.val=v
            m.suiv=self.queue
            self.queue.pred=m
            self.queue=m

    def defiler(self):
        if self.file_vide()==False: # on ne dépile que si la pile n'est pas vide
            if self.tete==self.queue: # cas où la file n'a qu'un seul élément
                self.tete=None
                self.queue=None
            else :
                self.tete=self.tete.pred  # le suivant de la liste devient la tête de la pile
                self.tete.suiv=None # comme c'est la tête il n'a pas de précédent

    def tete_file(self):
        if self.file_vide()==False: # que si la file n'est pas vide
            return self.tete.val
        else:
            return None


    def affiche_file(self):
        m=self.queue
        while m!=None:
            print(m.val, ' ',end='')
            m=m.suiv
        print()

FF=FileC()
print("File vide ? : ",FF.file_vide())
FF.enfiler(1)
FF.enfiler(3)
FF.enfiler(5)
FF.affiche_file()
print("File vide ? : ",FF.file_vide())
print("-------")
FF.defiler()
FF.affiche_file()
print("File vide ? : ",FF.file_vide())
print("-------")
FF.defiler()
FF.affiche_file()
print("File vide ? : ",FF.file_vide())
print("-------")
FF.defiler()
FF.affiche_file()
print("File vide ? : ",FF.file_vide())