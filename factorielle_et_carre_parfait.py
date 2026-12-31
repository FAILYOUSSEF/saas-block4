def factorielle(n):
    resultat = 1
    i = 1
    while i <=n:
        resultat = resultat * i
        i = i + 1
    return resultat

def est_carre_parfait(nombre):
    i=0
    while i <=nombre:
            result = i * i
            
            if result == nombre:
                return "true"
            i+=1
    else:
        return False

print(factorielle(0))
print(est_carre_parfait(50))