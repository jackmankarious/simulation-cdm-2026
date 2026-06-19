# Simulation Monte Carlo — Coupe du Monde 2026

Modélisation probabiliste du tournoi final de la Coupe du Monde 2026 : estimation, pour chaque équipe qualifiée, de sa probabilité de remporter la compétition.

## Idée du projet

Plutôt que de prédire un seul résultat, le projet modélise le niveau de chaque équipe comme une variable quantitative, puis simule des milliers de fois le tournoi pour observer la distribution des résultats possibles — une approche classique en modélisation de systèmes incertains (méthode de Monte Carlo).

## Méthodologie

1. **Données** : pour chaque équipe qualifiée, trois indicateurs sont récupérés dans `cdm_final.csv` — classement FIFA, forme récente, et qualité de l'effectif (estimée à partir de la valeur marchande).
2. **Normalisation** : les trois indicateurs sont ramenés sur une échelle de 0 à 1 par normalisation min-max, pour pouvoir être combinés.
3. **Score composite** : un score de niveau est calculé pour chaque équipe :
   `score = 0.6 × qualité_effectif + 0.3 × forme_récente + 0.1 × classement_FIFA`
4. **Modèle de match** : la probabilité qu'une équipe batte une autre est proportionnelle au rapport de leurs scores respectifs.
5. **Simulation du tournoi** : le tableau final (seizièmes de finale à la finale) est simulé match par match selon ce modèle probabiliste.
6. **Monte Carlo** : le tournoi complet est simulé 10 000 fois afin d'estimer, pour chaque équipe, son pourcentage de victoires finales.
7. **Visualisation** : les résultats sont affichés sous forme de graphique en barres (Matplotlib).

## Installation

```bash
pip install pandas matplotlib
```

## Utilisation

```bash
python main_cdm.py
```

Le script lit `cdm_final.csv`, calcule les scores normalisés, lance la simulation Monte Carlo, puis affiche un graphique des probabilités de victoire par équipe.

## Données

`cdm_final.csv` contient, pour chaque équipe qualifiée à la Coupe du Monde 2026 : son nom, son classement FIFA, un indicateur de forme récente, et une estimation de la qualité de son effectif.

## Résultat

![Probabilités de victoire par équipe](Graphique.png)

## Auteur

Jack Mankarious
