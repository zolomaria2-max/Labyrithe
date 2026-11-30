def existe_chemin(M, i, j):
    """Q2 — True si le graphe ORIENTÉ M admet un chemin de i à j.

    SANS récursion : calculez l'ensemble S des sommets accessibles
    depuis i par fermeture transitive ensembliste,

        S ← {i} ; tant que S grandit encore : S ← S ∪ succ(S)

    puis testez l'appartenance de j.

    Point de style important : PAS de `while True` + `break` —
    écrivez une condition de sortie explicite dans le `while`
    (mémorisez la taille précédente de S ; la boucle tourne tant
    que S grandit, et termine car S est borné).

    >>> D = [[0, 1, 0],
    ...      [0, 0, 1],
    ...      [1, 0, 0]]
    >>> existe_chemin(D, 0, 2)
    True
    >>> existe_chemin(D, 2, 1)
    True
    >>> existe_chemin(D, 1, 1)
    True
    """
    suc = succ(M)
    S = {i}
    taille_avant = -1                  # force le 1er tour
    while len(S) != taille_avant:      # tant que S grandit encore
        taille_avant = len(S)
        for v in list(S):              # list(S) : on ne modifie pas S pendant qu'on le parcourt
            S |= suc[v]                # S ← S ∪ succ(S)
    return j in S



#B1

def sortie_labyrinthe(labyrinthe):
    entree=labyrinthe[0][0]
    nb_colonne
    
    
