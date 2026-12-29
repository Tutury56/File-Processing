with open("Organisation\Anti_Doublons.py","r") as A:
    exec A.read()
with open("Organisation\Serie_en_Doublons.py","r") as A:
    exec A.read()
with open("Organisation\Anti_Temporaire.py","r") as A:
    exec A.read()
with open("Organisation\Recherche_Chapitre_absent.py","r") as A:
    exec A.read()
with open("Rapport.txt","w")as W:
    W.write("Rapport de modification :\n\n")
    W.write("Chapitre Doublons :\n")
    with open("Organisation\Doublons.txt","r") as A:
        W.write(A.read())
    W.write("\n\nSerie en Doublons :\n")
    with open("Organisation\serie_en_double.txt","r") as A:
        W.write(A.read())
    W.write("\n\nFichier Temporaire :\n\n")
    with open("Organisation\Fichier_Tmp.txt","r") as A:
        W.write(A.read())
    W.write("\n\nChapitre Absent :\n\n")
    with open("Organisation\Recherche_Chapitre_absent.txt","r") as A:
        W.write(A.read())
