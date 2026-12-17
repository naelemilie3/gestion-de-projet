# -*- coding: utf-8 -*-
"""
Created on Thu Dec 17 12:52:56 2026

@author: Lenovo X280
"""

import random


nombres = list(range(1, 99))
random.shuffle(nombres)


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
    

    case_choisie = random.choice(cases_disponibles)
    cases[case_choisie].append(nombre_tire)

for nom_case, contenu in cases.items():
    print(f"Case {nom_case} ({len(contenu)}/20 nombres) : {sorted(contenu)}")