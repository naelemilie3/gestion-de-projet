# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 21:19:43 2026

@author: emili
"""

import random

#créer une liste comportant les nombres de 1 à 98
nombres = list(range(1, 101))
random.shuffle(nombres)

#initialise cases
cases = {
    'A': [],
    'B': [],
    'C': [],
    'D': [],
    'E': []
}
#initialiser le nombre max de nombre par case
CAPACITE_MAX = 20


for nombre_tire in nombres:

    cases_disponibles = [
        nom for nom, contenu in cases.items() 
        if len(contenu) < CAPACITE_MAX
    ]
    
#place le nombre aléatoirement dans une case
    case_choisie = random.choice(cases_disponibles)
    

    cases[case_choisie].append(nombre_tire)

#affiche dans la console les tableaux
for nom_case, contenu in cases.items():
    print(f"Case {nom_case} ({len(contenu)}/20 nombres) : {sorted(contenu)}")