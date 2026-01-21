#recherche dicotomique
def recherche_dicotomique(T,v):
    inf=0
    sup=len(T)+1
    while inf<=sup:
        m=(inf+sup)//2
        if T[m]==v:
            return True
        elif T[m]<v:
            inf = m+1
        else:
            sup = m-1
    return False