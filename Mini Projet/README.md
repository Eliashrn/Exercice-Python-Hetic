# Les logements Airbnb à New York en 2019

## La question étudiée
Comment se répartit l'offre Airbnb à New York, et qu'est-ce qui fait varier les prix ?

1. Où se trouvent les annonces, et combien y en a-t-il par habitant ?
2. Qu'est-ce qui fait varier le prix : l'arrondissement ou le type de logement ?
3. Quel est le poids des hôtes qui ont plusieurs annonces ?
4. Comment les derniers avis se répartissent-ils dans le temps ?

## La source
- Jeu : [New York City Airbnb Open Data](https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data) (Kaggle), fichier `AB_NYC_2019.csv`
- Date de téléchargement : À COMPLÉTER
- Licence : À COMPLÉTER (voir la page Kaggle)
- Population par arrondissement : [recensement américain 2020](https://www.nyc.gov/assets/planning/download/pdf/planning-level/nyc-population/census2020/dcp_2020-census-briefing-booklet-1.pdf)

## Installation
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS et Linux
source .venv/bin/activate
pip install -r requirements.txt
```

## Ordre d'exécution
1. `notebooks/01_exploration.ipynb`
2. `notebooks/02_nettoyage.ipynb` (crée `data/processed/airbnb_propre.csv`)
3. `notebooks/03_analyse.ipynb`

## Principaux résultats
- Manhattan (44,3 %) et Brooklyn (41,1 %) regroupent la majorité des annonces.
- Prix médian : 160 $ pour un logement entier, 70 $ pour une chambre privée.
- 13,8 % des hôtes gèrent 33,9 % des annonces.

![Annonces par habitant](figures/2_annonces_par_habitant.png)
![Prix par arrondissement et type](figures/4_prix_arrondissement_type.png)

## Les limites
- Données de 2019, avant le Covid.
- Prix affichés, pas les prix payés.
- Pas de données de réservation : la date du dernier avis ne mesure pas la demande.
- Certaines annonces sont peut-être inactives.
