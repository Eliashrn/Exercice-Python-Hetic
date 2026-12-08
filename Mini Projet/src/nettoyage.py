import pandas as pd


def charger_donnees_brutes(chemin):
    """Lit le fichier d'origine en fixant les types dès le départ."""
    return pd.read_csv(
        chemin,
        dtype={"id": str, "host_id": str},
        parse_dates=["last_review"],
    )


def charger_donnees_propres(chemin):
    """Lit le fichier nettoyé (un CSV ne garde pas les types)."""
    return pd.read_csv(
        chemin,
        dtype={
            "id": str,
            "host_id": str,
            "neighbourhood_group": "category",
            "room_type": "category",
        },
        parse_dates=["last_review"],
    )


def remplir_textes_manquants(annonces):
    return annonces.fillna({"name": "Inconnu", "host_name": "Inconnu"})


def remplir_avis_par_mois(annonces):
    """Une annonce sans aucun avis a 0 avis par mois."""
    resultat = annonces.copy()
    sans_avis = resultat["number_of_reviews"] == 0
    resultat.loc[sans_avis, "reviews_per_month"] = 0
    return resultat


def retirer_valeurs_impossibles(annonces):
    """Garde les prix positifs et les séjours minimum d'un an au plus."""
    prix_valide = annonces["price"] > 0
    sejour_valide = annonces["minimum_nights"] <= 365
    return annonces[prix_valide & sejour_valide]
