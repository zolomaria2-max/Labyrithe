from random import *

class Labyrinthe:
    def __init__(self, n, m):
        self.ligne = m
        self.colonne = n
        self.ordre = n*m
        self.contenue = []


        def generer(self, n, m ):
            compteur = 0
            for i in range(n):
                self.contenue.append([])
                for j in range(m):
                    self.contenu[i].append(compteur)
                    compteur += 1


        def creer_arretes(self):
            # return un bool
            possible = []
            for ligne in self.contenue:
                for sommet in ligne:
                    if sommet%self.colonne==0 and sommet!=0:
                        possible.append((sommet,sommet - self.colonne))
                        possible.append((sommet, sommet + self.colonne))
                        possible.append(sommet, sommet + 1)

                    if sommet+1%self.colonne==0 and sommet!=self.colonne:
                        possible.append((sommet,sommet - self.colonne))
                        possible.append((sommet, sommet + self.colonne))
                        possible.append(sommet, sommet - 1)


                    if sommet==0:
                        possible.append((0, 1))
                        possible.append((0, self.colonne))

                    if sommet==self.colonne:
                        possible.append((sommet, 2*self.colonne))
                        possible.append((sommet, self.colonne-1))



                    if sommet>self.colonne:







        def creer_matrice_adjacence(self, n, m):
            pass

        def existe_chemin(self):
            pass


