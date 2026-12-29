#!/usr/bin/python
#!-*-coding:utf-8 -*-
import fnmatch
import shutil,os
Liste1=[]
Liste=os.listdir(".")
if "Doublons" in Liste:
    for Fichier in os.listdir("Doublons"):
        for Name in os.listdir("Doublons/"+Fichier):
            os.remove("Doublons/"+Fichier+"/"+Name)
        if len(os.listdir("Doublons/"+Fichier))==0:
            os.rmdir("Doublons/"+Fichier)