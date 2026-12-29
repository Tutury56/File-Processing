#!/usr/bin/env python3
"""Liste les chapitres manquants de chaque série.

Pour chaque source « … (EN) » / « … (FR) » et chaque série, on prend le dernier
nombre du nom de chaque .cbz (« Ch. 12.cbz » -> 12), on trie, et on signale les trous.
Résultat : Organisation/Recherche_Chapitre_absent.txt (vide s'il ne manque rien).
À lancer après Anti_Doublons.py, qui retire les copies « … (2).cbz ».
"""
import os
import re


def numeros_chapitres(dossier_serie):
    numeros = []
    for fichier in os.listdir(dossier_serie):
        if fichier.endswith(".cbz"):
            nombres = re.findall(r"\d+", fichier)
            if nombres:
                numeros.append(int(nombres[-1]))
    return sorted(set(numeros))


def chapitres_manquants(numeros, serie, source):
    lignes = []
    if numeros and numeros[0] > 1:
        lignes.append(f"il manque {numeros[0] - 1} chapitre(s) au debut de la serie {serie} dans l'extension {source}")
    for avant, apres in zip(numeros, numeros[1:]):
        if apres - avant > 1:
            lignes.append(f"il manque {apres - avant - 1} chapitre(s) entre les chapitres {avant} et {apres} "
                          f"de la serie {serie} dans l'extension {source}")
    return lignes


def main():
    os.makedirs("Organisation", exist_ok=True)
    with open("Organisation/Recherche_Chapitre_absent.txt", "w") as rapport:
        for source in sorted(os.listdir(".")):
            if not ("(EN)" in source or "(FR)" in source) or not os.path.isdir(source):
                continue
            for serie in sorted(os.listdir(source)):
                chemin = os.path.join(source, serie)
                if os.path.isdir(chemin):
                    for ligne in chapitres_manquants(numeros_chapitres(chemin), serie, source):
                        rapport.write(ligne + "\n")


main()
