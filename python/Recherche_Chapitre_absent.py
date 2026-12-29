#!/usr/bin/python
#!-*-coding:utf-8 -*-
import fnmatch
import shutil,os
import sys

def write_in_file(file_adress, texte, value = "a"):
    with open(file_adress,value) as file:
        file.write(texte)
        
def write_csv(list_ext):
    '''
    Prend en paramètre une liste et un tableau
    list_ext est une liste contenant des noms de fichiers
    return : 0 s'il n'y a pas d'erreur et 1 s'il y en a une.
    '''
    if(len(list_ext) == 0):
        return 1
    Chap_abs = ""
    for est in list_ext:
        Chap_abs = Chap_abs + ext + "|e|"
        
        list_ser = os.listdir(ext)
        if(list_ser != []):
            Chap_abs = Chap_abs + list_ser[0] + "|s|"
            chap = os.listdir(ext+"/"+list_ser[0])
            nbchap = len(chap)
            i = 0
            if fnmatch.fnmatch(chap[0],"*.cbz"):
                Chap_abs += chap[0]
            else:
                i+=1
            for j in range(1, nbchap):
                if fnmatch.fnmatch(chap[j],"*.cbz"):
                    Chap_abs = Chap_abs + "|c|" + chap[j]
                else:
                    i+=1
            if(i == nbchap):
                Chap_abs = Chap_abs + "NoChapter"
            for k in range(1,len(list_ser)):
                ser = list_ser[k]
                Chap_abs = Chap_abs + "|s|" + ser + "|s|"
                chap = os.listdir(ext+"/"+ser)
                nbchap = len(chap)
                i = 0
                if fnmatch.fnmatch(chap[0],"*.cbz"):
                    Chap_abs += chap[0]
                else:
                    i+=1
                for j in range(1, nbchap):
                    if fnmatch.fnmatch(chap[j],"*.cbz"):
                        Chap_abs = Chap_abs + "|c|" + chap[j]
                    else:
                        i+=1
                if(i == nbchap):
                    Chap_abs = Chap_abs + "NoChapter"
        else:
            Chap_abs += "NoSerie"
        
    write_in_file("Organisation/Recherche_Chapitre_absent.csv", Chap_abs, "w")
    return 0

def main():
    list_file = os.listdir(".")
    list_ext =[]
    for i in range(len(list_file)):
        if "(EN)" in list_file[i] or "(FR)" in list_file[i]:
            list_ext.append(list_file[i])
    write_csv(list_ext)


def read_csv(list_ext):
    readcsv = ""
    with open("Organisation/Recherche_Chapitre_absent.csv","r") as Chap_abs:
        readcsv = Chap_abs.read()

    splt_ext = readcsv.split("|e|")
    
    for i in range(len(splt_ext)):
        if(i%2 == 1):
            cur_ext = splt_ext[i]
        else:
            splt_ser = splt_ext[i].split("|s|")
            cur_ser = splt_ser[0]
            splt_chap = splt_ser[1].split("|c|")
            num_chap = []
            for chap in splt_chap:
                if(cur_ext == "Webtoons.com (FR)" or cur_ext == "Webtoons.com (EN)"):
                    j = 4
                    t_chap = len(chap)
                    num
                    while(j < t_chap):
                        
                        j+=1
    
    nombre=0
    seen=[]
    actual_serie=None
    for ext in list_ext:
        if ext in seen:
            actual_serie = serie
        else :
            serie =liste.split("|All Series|")

            for chapitre in serie:
                if chapitre !="":
                    Pant=chapitre.split("|Serie|")
                    Name=Pant[1]
                    chap=Pant[2].split(";")
                    for glouc in chap:
                        lis=0
                        if "Webtoons.com (EN)"in str(val):
                            if len(str(glouc))>5 and len(str(glouc))!=0 and not glouc[len(str(glouc))-5].isdigit():
                                il=len(str(glouc))-9
                            else:
                                il=len(str(glouc))-5
                            nb=1
                            while il>=0 and glouc[il]!=" "and glouc[il].isdigit():
                                lis+=int(glouc[il])*nb
                                nb=nb*10
                                il+=-1
                            listage.append(lis)
                    A = ""
                    if len(listage)!=0:
                        listage.sort()
                        if listage[0]>1:
                           A+=("il manque "+str(listage[0]-1)+" chapitre au debut de la serie "+Name.decode("utf-8")+" dans l'extension "+val+"\n")
                        for i in range(1,len(listage)):
                            if listage[i]-listage[i-1]>1:
                                A+=("il manque "+str(listage[i]-listage[i-1]-1)+" chapitre entre les chapitres "+str(listage[i-1])+" et "+str(listage[i])+" de la serie "+Name.decode("utf-8")+" dans l'extension "+val+"\n")
                    write_in_file("Organisation/Recherche_Chapitre_absent.txt",A)
            listage=[]
        val=liste
