
def succ(M):
    """Q1 — Liste des ensembles de successeurs de chaque sommet
    d'un graphe ORIENTÉ (Définition 2.2.9).

    Renvoie une liste de n ensembles : succ(M)[i] est l'ensemble des
    sommets j tels que l'arc i -> j existe.

    >>> D = [[0, 1, 0],
    ...      [0, 0, 1],
    ...      [1, 0, 0]]
    >>> succ(D)
    [{1}, {2}, {0}]
    """
    Liste= [set() for elt in M]
    for i in range (len(M)): 
        for j in range(len(M[i])):
            if M[i][j]==1:
                Liste[i].add(j)
    return Liste            
    raise NotImplementedError()


D = [[0, 1, 0],[0, 0, 1],[1, 0, 0]]
print(succ(D))

def pred(M):
    """Q1 — Liste des ensembles de prédécesseurs de chaque sommet
    d'un graphe ORIENTÉ (Définition 2.2.9).

    >>> D = [[0, 1, 0],
    ...      [0, 0, 1],
    ...      [1, 0, 0]]
    >>> pred(D)
    [{2}, {0}, {1}]
    """
    Liste= [set() for elt in M]
    for i in range (len(M)):
        for j in range(len(M[i])):
            if M[i][j]==1:
                Liste[j].add(i)
    return Liste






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

def cree_matrice_adjacence(n, aretes):
    """Matrice d'adjacence du graphe simple d'ordre n de liste d'aretes donnee.

    >>> cree_matrice_adjacence(3, [(0, 1), (1, 2)])
    [[0, 1, 0], [1, 0, 1], [0, 1, 0]]
    >>> cree_matrice_adjacence(2, [])
    [[0, 0], [0, 0]]
    """
    # --- Question 1 : a completer ---
    M = [[0] * n for _ in range(n)]
    for a,b in aretes:
        M[a][b]=1
        M[b][a]=1        
    return M

#B1

def sortie_labyrinthe(labyrinthe):
    
    
    
    
