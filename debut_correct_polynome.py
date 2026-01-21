N=5

def initialisation_polynome():
    P=[]
    for i in range(0,N+1):
        P.append(0.0)
    return P


def saisie_polynome(P):
    deg=int(input("Entrez le degré : "))
    while deg!=-1:
        if deg>=0 and deg<=N:
            P[deg]=float(input("entrez le coefficient du degré : "))
        else :
            print("On vous a dit un degré entre 0 et 50")
        deg=int(input("Entrez le degré : "))
    return P

def ecrire_polynome(P):
    premier=True
    for i in range(0,len(P)):
        if P[i]!=0.0:
            if premier :
                premier=False
                print(P[i],end='')
                if i==1:
                    print('X',end='')
                elif i!=0:
                    print('X',i,end='')
            else:
                print(' + ',P[i],end='')
                if i==1:
                    print('X',end='')
                elif i!=0:
                    print('X',i,end='')
    print()

def somme_polynome(P1,P2):
    P3=[]
    for i in range(0,len(P1)):
        P3.append(P1[i]+P2[i])
    return P3

polyp=initialisation_polynome()
polyp2=initialisation_polynome()
polyp=saisie_polynome(polyp)
polyp2=saisie_polynome(polyp2)
ecrire_polynome(polyp)
ecrire_polynome(polyp2)
som_polyp=somme_polynome(polyp,polyp2)
ecrire_polynome(som_polyp)