Projet Python : tirage aléatoire et répartition



Contexte du projet

Ce projet a été réalisé en Python dans le cadre du module Culture Numérique avec GitHub. Le programme python consiste à répartir aléatoirement 98 nombres dans cinq cases (A, B, C, D et E), dont chacune a une capacité de 20 nombres maximum.



Objectifs

Les objectifs sont de générer aléatoirement une liste de nombres entiers de 1 à 98 puis de les mélanger pour obtenir un ordre aléatoire.
Une fois cet ordre obtenu, chaque nombre est placé dans l'une des cinq cases A, B, C, D et E. Or elles sont limités à 20 nombres maximum. 
On conclut le programme sur un affichage croissant des nombres contenus dans chaque case.



Fonctionnalités réalisées

Création des nombres entiers de 1 à 100 : range().
Mélange aléatoire de la liste : utilisation de random.shuffle().
Gestion des cases : stockage des nombres dans un dictionnaire contenant cinq listes, de A à E.
Répartition aléatoire pour chaque nombre : sélection d'une case contenant moins de 20 nombres, avec random.choice().
Contrôle de capacité : exclusion des cases ayant déjà atteint la contenance max.
Affichage des résultats : organisation des nombres case dans l'ordre croissant sorted(), ainsi que du nombre de valeurs qu'elle contient.
Les nombres sont répartis sans doublon entre les cinq cases. 
La répartition change à chaque exécution et n'est pas nécessairement équilibrée entre les cases.



Technologies utilisées

Le langage de programmation utilisé afin d'effectuer ce projet est la version 3.13 de Python. 
Dans le code, le module random a été utiliser, afin de mélanger les nombres de la liste et choisir la case aléatoirement, ainsi que des listes et des dictionnaires, aucune bibliothèque externe n'a été nécessaire pour ce projet. 
Afin d'héberger le projet et pouvoir collaborer efficacement, Git et GitHub ont été utiliser.



Exécution du programme

Afin de lancer le programme, il faut ouvrir un terminal et exécuter la commande 'python projetGitHub_PY_NAEL.py. Lorsqu'il est exécuté, le programme affiche les cinq cases, le nombre de valeurs qu'elles contiennent et les nombres attribués.
