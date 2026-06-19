from io import BytesIO
from matplotlib import pyplot as plt
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import pandas as ps
import requests
import random

tableau = ps.read_csv('cdm_final.csv')

classement_min = tableau['Classement_FIFA'][0] #Initialisation à la 1re valeur du tableau
classement_max = tableau['Classement_FIFA'][0] #Initialisation à la 1re valeur du tableau

# Recherche de l'équipe 1re du classement FIFA
for i in tableau['Classement_FIFA']:
    if i < classement_min:
        classement_min = i

# Recherche de l'équipe dernière du classement FIFA
for i in tableau['Classement_FIFA']:
    if i > classement_max:
        classement_max = i

equipe_la_plus_en_forme = tableau['Forme_récente'][0] #Initialisation à la 1re valeur du tableau
equipe_la_moins_en_forme = tableau['Forme_récente'][0] #Initialisation à la 1re valeur du tableau

# Recherche de l'équipe qui a la pire forme
for i in tableau['Forme_récente']:
    if i < equipe_la_moins_en_forme:
        equipe_la_moins_en_forme = i 

# Recherche de l'équipe qui a la meilleure forme 
for i in tableau['Forme_récente']:
    if i > equipe_la_plus_en_forme:
        equipe_la_plus_en_forme = i

 
meilleur_effectif = tableau['Qualité_effectif'][0] #Iniialisation à la 1re valeur du tableau
pire_effectif = tableau['Qualité_effectif'][0] #Initialisation à la 1re valeur du tableau

#Recherche de l'équipe qui a le pire effectif (Basé sur les valeurs marchandes des équipes)
for i in tableau['Qualité_effectif']:
    if i < pire_effectif:
        pire_effectif = i

#Recherche de l'équipe qui a le meilleur effectif (Basé sur les valeurs marchandes des équipes)
for i in tableau['Qualité_effectif']:
    if i > meilleur_effectif:
        meilleur_effectif = i 



#Utilisation de la normalisation min_max

#Pour le classement fifa 

classement_normalise = []

for i in range(len(tableau)):
    classement = tableau['Classement_FIFA']
    x_normalise_init = (classement[i] - classement_min)/(classement_max - classement_min)
    x_normalise_classement = 1 - x_normalise_init
    classement_normalise.append(x_normalise_classement)




#Pour l'équipe la plus en forme

tab_forme = []

for i in range(len(tableau)):
    forme = tableau['Forme_récente']
    x_normalise_forme = (forme[i] - equipe_la_moins_en_forme)/(equipe_la_plus_en_forme - equipe_la_moins_en_forme)
    tab_forme.append(x_normalise_forme)


#Pour le meilleur effectif

tab_effectif = []

for i in range(len(tableau)):
    qualite = tableau['Qualité_effectif']
    x_normalise_effectif = (qualite[i] - pire_effectif)/(meilleur_effectif - pire_effectif)
    tab_effectif.append(x_normalise_effectif)


#Ajout de ces 3 nouvelles colonnes au fichier csv

tableau['Classement_FIFA_normalisé'] = classement_normalise
tableau['Qualité_effectif_normalisée'] = tab_effectif
tableau['Forme_récente_normalisée'] = tab_forme

tableau.to_csv('cdm_normalise.csv', index=False)

#Score final (60%, 30%, 10%)
score = []
for i in range(len(tableau)):
    score_final = 0.6*tab_effectif[i] + 0.3*tab_forme[i] + 0.1*classement_normalise[i]
    score.append(score_final)

tableau['Final'] = score

tableau.to_csv('cdm_final.csv', index=False)

qualifies = {} #dictionnaire avec le nom des équipes en clé et leur score en valeur

for i in range(len(tableau)):
    equipe = tableau['Nom']
    score = tableau['Final']
    qualifies[equipe[i]] = score[i]


def match(equipe1, equipe2):
    score_eq1 = qualifies[equipe1]
    score_eq2 = qualifies[equipe2]

    p_eq1 = (score_eq1)/(score_eq1 + score_eq2)

    tirage = random.random()

    if tirage < p_eq1:
        return equipe1
    else:
        return equipe2

#simulation du tournoi 

seiziemes = [
    ('Corée du Sud', 'Bosnie-Herzégovine'),
    ('Equateur', 'Sénégal'),
    ('Colombie', 'Croatie'),
    ('Us', 'Egypte'),
    ('Brésil', 'Japon'),
    ('Pays-bas', 'Maroc'),
    ('Espagne', 'Autriche'),
    ('Argentine', 'Uruguay'),
    ('Mexique', 'Suède'),
    ('Canada', 'Iran'),
    ('Turquie', 'Australie'),
    ('Allemagne', 'Côte d\'Ivoire'),
    ('Belgique', 'Congo'),
    ('France', 'Suisse'),
    ('Portugal', 'Norvège'),
    ('Angleterre', 'Jordanie')]

def tournoi():

    huitiemes = []

    for equipe_A, equipe_B in seiziemes:
        gagnant = match(equipe_A,equipe_B)
        huitiemes.append(gagnant)

    quarts = []

    for i in range(0, len(huitiemes), 2):
        gagnant = match(huitiemes[i], huitiemes[i+1])
        quarts.append(gagnant)

    demies = []

    for i in range(0, len(quarts), 2):
        gagnant = match(quarts[i], quarts[i+1])
        demies.append(gagnant)

    finale = []

    for i in range(0, len(demies), 2):
        gagnant = match(demies[i], demies[i+1])
        finale.append(gagnant)
 
    vainqueur = match(finale[0], finale[1])
    return vainqueur

#Simulation de Monte Carlo 

random.seed(67)

stats = {}

for eqA, eqB in seiziemes:
    stats[eqA] = 0
    stats[eqB] = 0


N = 10000

for i in range(N):
    champion_du_monde = tournoi()
    stats[champion_du_monde] += 1


#Calcul des pourcentages de chance de gagner la cdm26 pour chaque équipe

chances = {}

for pays, victoire in stats.items():
    chances[pays] = (victoire/N) *100


#tracé graphique

pays = list(chances.keys())
gagner = list(chances.values())

graphique = plt.bar(pays, gagner)
plt.bar_label(graphique, fmt='%.1f%%', padding=3, fontsize=8)
plt.xticks(rotation=90, ha = 'center', fontsize = 9, va =  'top')
plt.tight_layout()
plt.show()