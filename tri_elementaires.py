
def tri_insertion(tableau):
    for i in range(1,len(tableau)):
        en_cours = tableau[i]
        j = i
        #décalage des éléments du tableau }
        while j>0 and tableau[j-1]>en_cours:
            tableau[j]=tableau[j-1]
            j = j-1
        #on insère l'élément à sa place
        tableau[j]=en_cours
    return tableau


def tri_selection(tableau):
    nb = len(tableau)
    for en_cours in range(0,nb):
        plus_petit = en_cours
        for j in range(en_cours+1,nb) :
            if tableau[j] < tableau[plus_petit] :
                plus_petit = j
        if min is not en_cours :
            temp = tableau[en_cours]
            tableau[en_cours] = tableau[plus_petit]
            tableau[plus_petit] = temp
    return tableau

def tri_bulle(tableau):
    permutation = True
    passage = 0
    while permutation == True:
        permutation = False
        passage = passage + 1
        for en_cours in range(0, len(tableau) - passage):
            if tableau[en_cours] > tableau[en_cours + 1]:
                permutation = True
                # On echange les deux elements
                temp=tableau[en_cours]
                tableau[en_cours]=tableau[en_cours + 1]
                tableau[en_cours + 1]=temp
    return tableau

TabI= [40, 31, 50, 13, 37, 25, 6, 41, 7, 35, 26, 47, 42, 7, 3, 21, 20, 43, 3, 19, 39, 42, 39, 18, 36, 5, 2, 32, 9, 31, 31, 2, 37, 20, 38, 2, 0, 12, 47, 42, 9, 24, 47, 21, 27, 44, 50, 16, 1, 50, 10, 49, 21, 8, 39, 20, 34, 16, 40, 24, 8, 12, 3, 20, 29, 17, 14, 48, 14, 27, 44, 0, 27, 24, 0, 40, 4, 37, 24, 14, 14, 15, 46, 15, 29, 27, 12, 50, 50, 17, 13, 3, 30, 38, 31, 32, 7, 22, 49, 14]

print("Tri par insertion")
TabI=tri_insertion(TabI)
print(TabI)

print("Tri par selection")
TabI=tri_insertion(TabI)
print(TabI)

print("Tri à bulles")
TabI=tri_bulle(TabI)
print(TabI)