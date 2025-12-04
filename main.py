"""Fonctions donnant le nombre de répétitions consécutives d'un caractère
dans une chaîne de caractères et les encode sous forme de liste de tuples 
(caractère, nombre d'occurrences)
"""
#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)

#### Fonctions secondaires


def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne de caractères 
    passée en argument selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    liste_caractere = [s[0]]
    occ = [1]
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            occ[-1] += 1
        else:
            liste_caractere.append(s[i])
            occ.append(1)
    return list(zip(liste_caractere, occ))
    # liste_caractere = [s[0]]
    # occ = [1]
    # k=1
    # while(k<len(s)):
    #     if s[k] in liste_caractere:
    #         occ[-1] += 1
    #     else:
    #         liste_caractere.append(s[k])
    #         occ.append(1)
    #     k+=1
    # return list(zip(liste_caractere, occ))


def artcode_r(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée 
    en argument selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    if len(s) == 0:
        return []
    lettre = s[0]
    occ = 1
    while occ < len(s) and s[occ] == lettre:
        occ += 1
    return [(lettre, occ)] + artcode_r(s[occ:])


#### Fonction principale


def main():
    """Fonction principale exécutée lorsque le script est lancé directement"""
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
