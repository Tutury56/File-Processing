#!/usr/bin/python
#!-*-coding:utf-8 -*-
import fnmatch
import shutil,os
import time
with open("Organisation/serie_en_double.txt","w") as A:
    A.write("")

def Liste_elt(lien,name=""):
    return os.listdir(lien+"/"+name) 

def Dico_elt_W(Dico,elt):
    for val in Liste_elt(".",elt):
        Dico[val]=(elt,[])
    return Dico

def Dico_elt(Dico,elt):
    for val in Liste_elt(".",elt):
        if not val in Dico:
            Dico[val]=(elt,[])
        elif len(Dico[val][1])==[]:
            Dico[val]=(Dico[val][0],[elt])
        else:
            Dico[val]=(Dico[val][0],Dico[val][1]+[elt])
    return Dico

def recherche(Dico):
    for cle in Dico:
        if len(Dico[cle][1])>0:
            with open("Organisation/serie_en_double.txt","a") as A:
                A.write("\nLa serie "+cle+" de "+Dico[cle][0]+" en double dans "+str(Dico[cle][1])+"\n")
            with open("Organisation/serie_en_double_Perma.txt","a") as A:
                with open("Organisation/serie_en_double.txt","r") as B:
                    A.write(B.read())
                    
List_Principal=[]
for elt in Liste_elt("."):
    if "(EN)" in elt or "(FR)" in elt:
        List_Principal.append(elt)

Dico={}
for i in range(len(List_Principal)):
    elt=List_Principal[len(List_Principal)-i-1]
    if elt=="Webtoons.com (FR)":
        Dico_elt_W(Dico,elt)
    else:
        Dico_elt(Dico,elt)

recherche(Dico)
