#!/usr/bin/python
#!-*-coding:utf-8 -*-
import fnmatch
import shutil,os
Liste=os.listdir(".")
Liste1=[]
Chapitre_tmp={}
for i in range( len(Liste)):
    if "(EN)" in Liste[i] or "(FR)" in Liste[i]:
        Liste1.append(Liste[i])
for Fichier in Liste1:
    files_tmp=[]
    for Name in os.listdir(Fichier):
        files=[]
        for file in os.listdir(Fichier+"/"+Name):
            if  fnmatch.fnmatch(file,"*_tmp"):
                if not file in files:
                    files.append(file)
                    files_tmp.append([Name,files])
                    Chapitre_tmp[Fichier]=files_tmp
                for Fichier_a_supp in os.listdir(Fichier+"/"+Name+"/"+file):
                    os.remove(Fichier+"/"+Name+"/"+file+"/"+Fichier_a_supp)
                os.rmdir(Fichier+"/"+Name+"/"+file)
with open("Organisation/Fichier_Tmp.txt","w") as f:
    for Repertoire in Chapitre_tmp:
        f.write(" - "+Repertoire+":")
        for truc in Chapitre_tmp[Repertoire]:
            f.write("\n  -  "+truc[0]+":")
            for Fichier in truc[1]:
                f.write("\n   -   "+Fichier)
with open("Organisation/Fichier_Tmp_Perma.txt","a") as f:
    for Repertoire in Chapitre_tmp:
        f.write(" - "+Repertoire+":")
        for truc in Chapitre_tmp[Repertoire]:
            f.write("\n  -  "+truc[0]+":")
            for Fichier in truc[1]:
                f.write("\n   -   "+Fichier)