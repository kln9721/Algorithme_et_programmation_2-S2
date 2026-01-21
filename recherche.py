#methode 1 tableau trie
def recherche(T,v):
    i=0
    while i<len(T):
        if T[i] == v:
            return True
        elif T[i]>v:
            return False
        else:
            i+=1
    return False
#methode 2 tableau trie
def recherche(T,v):
    i=0
    while i<len(T) and T[i]<v:
        if T[i] == v:
            return True
        else:
            i+=1
    return False
    
#methode 1 tableau non trie
def recherche(T,v):
    i=0
    while i<len(T):
        if T[i] == v:
            return True
        else:
            i+=1
    return False