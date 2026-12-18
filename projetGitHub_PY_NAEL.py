# -*- coding: utf-8 -*-
"""
Created on Thu Dec 17 12:52:56 2026

@author: Lenovo X280
"""

import random

#créer une liste comportant les nombres de 1 à 100
nombres = list(range(1, 101))
random.shuffle(nombres)

#initialiser le nombre max de nombres par case
cases = {
    'A': [],
    'B': [],
    'C': [],
    'D': [],
    'E': []
}

CAPACITE_MAX = 20


for nombre_tire in nombres:

    cases_disponibles = [
        nom for nom, contenu in cases.items() 
        if len(contenu) < CAPACITE_MAX
    ]
    
#placer le nombre aléatoirement dans une des 5 cases
    case_choisie = random.choice(cases_disponibles)
    cases[case_choisie].append(nombre_tire)

#afficher dans la console les tableaux
for nom_case, contenu in cases.items():
    print(f"Case {nom_case} ({len(contenu)}/20 nombres) : {sorted(contenu)}")