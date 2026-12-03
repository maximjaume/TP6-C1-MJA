#! /usr/bin/env python3

"""
Implémentation du tri fusion de listes pythons et de listes chaînées
"""

import random
import math
import sys
import time
from TAD.listes_simplement_chainees import *
from igdb import *
from my_plot import *

nb_comparaisons = 0
nb_affectations = 0
nb_comparaisons_listes = 0
nb_affectations_listes = 0

def init_list_aleatoire(taille) : 
    """initialise une liste de taille entiers aléatoirement """
    L = []
    for i in range(taille):
        L.append(random.randint(1,taille))
    return L

def comparer_generique(e1,e2,cle=None): 
    """ Renvoie une valeur positive si e1>=e2
    On peut se contenter de renvoyer e1-e2 : en effet si e1>=e2; e1-e2>=0
    NB : attention à la nature du champ ! 
    On peut comparer des chaines avec les opérateurs habituels, 
    mais on ne peut pas en faire la soustraction... 
    Si cle est None, on compare directement les elements """

    if cle is None : 
        valeur1, valeur2 = e1, e2
    else : 
        valeur1, valeur2 = e1[cle], e2[cle]
    if valeur1 < valeur2:
        return -1
    if valeur1 > valeur2:
        return 1
    return 0

def comparer_ids(e1, e2):
    """Comparer deux jeux à partir de leur champ id_jeu"""
    if e1["id_jeu"] < e2["id_jeu"]:
        return -1
    elif e1["id_jeu"] > e2["id_jeu"]:
        return 1
    else:
        return 0


def comparer_annees(e1, e2):
    """Comparer deux jeux à partir de leur champ annee"""
    if e1["annee"] < e2["annee"]:
        return -1
    elif e1["annee"] > e2["annee"]:
        return 1
    else:
        return 0


def comparer_mois(e1, e2):
    """Comparer deux jeux à partir de leur champ mois"""
    if e1["mois"] < e2["mois"]:
        return -1
    elif e1["mois"] > e2["mois"]:
        return 1
    else:
        return 0


def comparer_noms(e1, e2):
    """Comparer deux jeux à partir de leur champ nom_jeu"""
    nom1 = e1["nom_jeu"].lower()
    nom2 = e2["nom_jeu"].lower()

    if nom1 < nom2:
        return -1
    elif nom1 > nom2:
        return 1
    else:
        return 0

    
################# TRI FUSION DE LISTES PYTHON ################# 

def est_triee(L,fn_comparaison):
    """Renvoie True si la liste Python est triée par ordre croissant."""
    return all(fn_comparaison(L[i - 1], L[i]) <= 0 for i in range(1, len(L)))
        
def tri_fusion(T, debut, fin,fn_comparaison): 
    # TODO : rien à faire

    if (debut < fin) :
        milieu = (debut + fin)//2
        tri_fusion(T, debut, milieu,fn_comparaison)
        tri_fusion(T, milieu + 1, fin,fn_comparaison)
        fusionner(T, debut, milieu, fin,fn_comparaison)

def fusionner(T, d, m, f,fn_comparaison):

    global nb_affectations
    global nb_comparaisons

    aux = T[d:f+1].copy() 				    # Copie des éléments à fusionner
    nb_affectations += len(aux)
    i = 0
    j = m - d + 1
    k = 0
    while i <= m - d and j <= f - d: 		# Fusion des deux parties triées
        nb_comparaisons += 1
        if  fn_comparaison(aux[i],aux[j]) <= 0:		
            T[d + k] = aux[i]; i += 1		# aux[i] est plus petit : on le place dans t
            nb_affectations += 1
        else:
            T[d + k] = aux[j] ; j += 1		# aux[j] est plus petit : on le place dans t
            nb_affectations += 1
        k += 1

    while i <= m - d:					    # Recopie des éléments restants de la partie gauche
        T[d+k] = aux[i]; i += 1; k += 1; nb_affectations += 1

    while j <= f - d:					    # Recopie des éléments restants de la partie droite
        T[d+k] = aux[j]; j += 1; k += 1; nb_affectations += 1

################# TRI FUSION DE LISTES CHAINEES ################# 

def liste_est_triee(L,fn_comparaison):
    """Renvoie True si une liste chaînée (ou son premier maillon) est triée."""
    cell = getattr(L, "tete", L)
    while cell is not None and cell.suivant is not None:
        if fn_comparaison(cell.valeur, cell.suivant.valeur) > 0:
            return False
        cell = cell.suivant
    return True

def creer_liste_chainee(L, nom, fn_legende, fn_data) :
    """ Insère les éléments d'une liste python dans une liste chainée, en gardant le même ordre. 
    On insère donc en tête dans la liste chainee en commençant par la fin de la liste python """

    # TODO: rien à faire

    LC = ListeChainee(nom, fn_legende, fn_data)
    for e in range(len(L)-1,-1,-1): 
        LC.inserer_tete(L[e])
    return LC

def milieu(cell) : 
    """ Renvoie un pointeur vers le milieu de la liste chainée """
    global nb_affectations_listes
    if cell is None:
        return None
    lent = cell
    rapide = cell.suivant
        # nb_affectations_listes += 1

    while rapide is not None and rapide.suivant is not None: 
        # nb_affectations_listes += 2
        lent = lent.suivant
        rapide = rapide.suivant.suivant

    return lent

def tri_fusion_liste_chainee(tete,fn_comparaison,fn_fusion=None):
    """Trie une liste chaînée; fn_fusion choisit la fusion récursive ou itérative."""

    # TODO: rien à faire 

    global nb_affectations_listes
    global nb_comparaisons_listes

    if fn_fusion is None:
        fn_fusion = fusionner_listes_chainees_rec

    if tete is not None and tete.suivant is not None: 
        # Au moins deux cellules : on peut trouver un milieu
        m = milieu(tete)

        # On coupe en deux à partir du milieu
        droite = m.suivant
        m.suivant = None 
        nb_affectations_listes += 1 

        # On trie récursivement chaque liste 
        gauche = tri_fusion_liste_chainee(tete,fn_comparaison,fn_fusion)
        droite = tri_fusion_liste_chainee(droite,fn_comparaison,fn_fusion)
        return fn_fusion(gauche,droite,fn_comparaison)
    else : 
        return tete

def fusionner_listes_chainees_rec(cell1,cell2,fn_comparaison):
    """ TODO : Fusionner deux listes triées pour produire une liste globalement triée
    De manière récursive ! """

    global nb_comparaisons_listes
    global nb_affectations_listes

    if cell1 is None:
        return cell2
    if cell2 is None:
        return cell1
    nb_comparaisons_listes += 1
    if fn_comparaison(cell1.valeur, cell2.valeur) <= 0:
        cell1.suivant = fusionner_listes_chainees_rec(cell1.suivant, cell2, fn_comparaison)
        nb_affectations_listes += 1
        return cell1
    cell2.suivant = fusionner_listes_chainees_rec(cell1, cell2.suivant, fn_comparaison)
    nb_affectations_listes += 1
    return cell2


def fusionner_listes_chainees(cell1, cell2,fn_comparaison):
    """ TODO: Fusionner deux listes chaînées triées pour produire une liste globalement triée
    De manière itérative ! """

    global nb_comparaisons_listes
    global nb_affectations_listes

    if cell1 is None:
        return cell2
    if cell2 is None:
        return cell1

    nb_comparaisons_listes += 1
    if fn_comparaison(cell1.valeur, cell2.valeur) <= 0:
        tete = fin = cell1
        cell1 = cell1.suivant
    else:
        tete = fin = cell2
        cell2 = cell2.suivant
    while cell1 is not None and cell2 is not None:
        nb_comparaisons_listes += 1
        if fn_comparaison(cell1.valeur, cell2.valeur) <= 0:
            fin.suivant = cell1
            cell1 = cell1.suivant
        else:
            fin.suivant = cell2
            cell2 = cell2.suivant
        fin = fin.suivant
        nb_affectations_listes += 1
    fin.suivant = cell1 if cell1 is not None else cell2
    nb_affectations_listes += 1
    return tete


################# BENCHMARK ################# 

def benchmark(L, nom_liste, taille_max,nombre_pas=20, fn_comparaison=None,
              fn_fusion_liste= None):
    """Mesure les performances des fonctions `tri_fusion` sur les données de la liste python L """
    
    global nb_affectations
    global nb_comparaisons
    global nb_affectations_listes
    global nb_comparaisons_listes

    if len(L) < taille_max : 
        sys.stderr.write("La liste fournie est trop petite !\n")
        return 

    if fn_comparaison is None: 
        fn_comparaison = comparer_generique
    if fn_fusion_liste is None:
        fn_fusion_liste = fusionner_listes_chainees_rec

    pas = max(1,taille_max//nombre_pas)
    values_abs = []
    values_ord_comparaisons = []
    values_ord_affectations = []
    values_ord_duree = []
    values_ord_comparaisons_listes = []
    values_ord_affectations_listes = []
    values_ord_duree_listes = []
    nombre_essais = 1   # On peut faire plusieurs essais si chaque essai est différent, mais ce n'est pas le cas ici 

    for n in range(1,taille_max+1, pas):
        nb_affectations = 0
        nb_comparaisons = 0
        nb_affectations_listes = 0
        nb_comparaisons_listes = 0
        duree = 0
        duree_listes = 0
        for essai in range(0,nombre_essais):
            L1 = L[:n].copy()
            L2 = creer_liste_chainee(L1,nom_liste, afficher_legende_tabulaire, afficher_data_tabulaire)
            debut = time.perf_counter()
            tri_fusion(L1, 0, n-1,fn_comparaison)
            fin = time.perf_counter()
            duree += 1000 * (fin - debut)

            debut = time.perf_counter()
            L2.tete = tri_fusion_liste_chainee(L2.tete, fn_comparaison, fn_fusion_liste)
            fin = time.perf_counter()
            duree_listes += 1000 * (fin - debut)
            
        values_abs.append(n)
        values_ord_duree.append(duree/ nombre_essais)
        values_ord_duree_listes.append(duree_listes/ nombre_essais)
        values_ord_comparaisons.append(nb_comparaisons/ nombre_essais)
        values_ord_affectations.append(nb_affectations/ nombre_essais)
        values_ord_comparaisons_listes.append(nb_comparaisons_listes/ nombre_essais)
        values_ord_affectations_listes.append(nb_affectations_listes/ nombre_essais)

    add_plot(values_abs,values_ord_comparaisons, "Tri fusion : comparaisons","*")
    add_plot(values_abs,values_ord_affectations, "Tri fusion : affectations","*")
    add_plot(values_abs,values_ord_comparaisons_listes, "Tri fusion de listes : comparaisons","+")
    add_plot(values_abs,values_ord_affectations_listes, "Tri fusion de listes : affectations","+")

    values_abs = []
    values_ord = []
    for n in range(1,taille_max+1, pas):
        values_abs.append(n)
        values_ord.append( n  * math.log2(n))
    add_plot(values_abs,values_ord, "n x Log2(n)","")

    nom_fichier = "".join(c if c.isalnum() or c in "-_" else "_" for c in nom_liste)
    write_plot("fusion_" + nom_fichier + ".png","taille liste à trier", "comparaisons|reorganisations", "Complexité du tri fusion pour la liste '" + nom_liste+"'")

    add_plot(values_abs,values_ord_duree, "Tri fusion : duree","*")
    add_plot(values_abs,values_ord_duree_listes, "Tri fusion de listes : duree","+")
    write_plot("durees_fusion_" + nom_fichier + ".png","taille liste à trier", "durée (ms)", "Tri fusion pour la liste '" + nom_liste+"'")



if __name__ == "__main__":
    
    # Partie 1 : tri fusion de listes d'entiers python  #################
    # 1) ajouter à tri_fusion le comptage des opérations et comparaisons
    # 2) implémenter la fonction est_triee
    # 3) tester et conclure en observant la courbe générée

    taille = 10000
    L = init_list_aleatoire(taille)
    print("est trié ?", est_triee(L,comparer_generique))

    nb_affectations = 0
    nb_comparaisons = 0
    tri_fusion(L, 0, len(L)-1,comparer_generique)

    print("Affectations :", nb_affectations, "comparaisons : ", nb_comparaisons)
    print("est trié ?", est_triee(L,comparer_generique))

    benchmark(L, "liste d'entiers", taille,20) 
    # on ne fournit pas de fonction de comparaison : comparer_generique sera utilisée

    # Partie 2 : tests sur des listes python de jeux #################

    #L = extraire_donnees("IGDB/jeux_consoles.csv", 10) # 10 éléments
    #L = extraire_donnees("IGDB/jeux_consoles.csv") # toute la liste !
    #L = extraire_donnees("IGDB/jeux_toutes_plateformes.csv", 10) # 10 éléments
    #L = extraire_donnees("IGDB/jeux_toutes_plateformes.csv") # toute la liste !

    #afficher_jeux_tabulaire(L)

    # TODO : Comment la liste est-elle triée au départ ?
    # trier pour déterminer si le tri est stable
    # Quelle est la complexité pratique du tri des jeux ?


    # Partie 3 : tri fusion de listes chainees #################

    #L = extraire_donnees("IGDB/jeux_consoles.csv") # toute la liste !
    #L = extraire_donnees("IGDB/jeux_toutes_plateformes.csv") # toute la liste !

    #L2 = creer_liste_chainee(L, "Jeux console", afficher_legende_tabulaire, afficher_data_tabulaire)  # affichage tabulaire tronqué
    #L2 = creer_liste_chainee(L, "Jeux console", afficher_legende_ligne, afficher_data_ligne) # affichage intégral sur une ligne 

    #L2.afficher()

    #L2.tete = tri_fusion_liste_chainee(L2.tete,comparer_mois)
    #print("Liste est triée par mois ?", liste_est_triee(L2,comparer_mois))

    #L2.tete = tri_fusion_liste_chainee(L2.tete,comparer_annees)
    #print("Liste est triée par annee ?", liste_est_triee(L2,comparer_annees))
    
    #L2.afficher()

    #i = int(input("Quel jeu souhaitez-vous afficher ? (saisir son indice, pas son id) > "))
    #afficher_fiche(L2.acces(i).valeur)

