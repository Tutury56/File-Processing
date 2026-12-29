#!/usr/bin/python
#!-*-coding:utf-8 -*-
import fnmatch
import shutil,os
import time
Liste1=[]
Liste=os.listdir(".")
if not "Doublons" in os.listdir("Organisation"):
    os.mkdir("Organisation/Doublons")
for i in range( len(Liste)):
    if "(EN)" in Liste[i] or "(FR)" in Liste[i]:
        Liste1.append(Liste[i])
for Fichier in Liste1:
    for Name in os.listdir(Fichier):
        for file in os.listdir(Fichier+"/"+Name):
            if  fnmatch.fnmatch(file,"*.cbz"):
                if file[len(str(file))-5]==")":
                    i=len(str(file))-6
                    Dragon=True
                    while i>=0 and file[i]!="(" and file[i].isdigit():
                        Dragon=False
                        i+=-1
                    if Dragon==False:
                        if not Fichier+" "+Name in os.listdir("Organisation") and not Fichier+" "+Name in os.listdir("Organisation/Doublons"):
                            os.mkdir("Organisation/"+Fichier+" "+Name)
                            shutil.move("Organisation/"+Fichier+" "+Name,"Organisation/Doublons")
                        if not file in os.listdir("Organisation/Doublons/"+Fichier+" "+Name):
                            shutil.move(Fichier+"/"+Name+"/"+file,"Organisation/Doublons/"+Fichier+" "+Name)
                    
with open("Organisation/Doublons.txt","w") as f:
    for Repertoire in os.listdir("Organisation/Doublons"):
        f.write("\n - "+Repertoire+":")
        for Fichier in os.listdir("Organisation/Doublons/"+Repertoire):
            f.write("\n   -   "+Fichier)
with open("Organisation/Sup_Doublons.py","w") as f:
    f.write("""#!/usr/bin/python\n#!-*-coding:utf-8 -*-\nimport fnmatch\nimport shutil,os\nListe1=[]\nListe=os.listdir(".")\nif "Doublons" in Liste:\n    for Fichier in os.listdir("Doublons"):\n        for Name in os.listdir("Doublons/"+Fichier):\n            os.remove("Doublons/"+Fichier+"/"+Name)\n        if len(os.listdir("Doublons/"+Fichier))==0:\n            os.rmdir("Doublons/"+Fichier)""")
