produit = "Clavier"
prix_ht = 19.90
quantite = 3
taux_tva = 0.2

total_ht = quantite * prix_ht
total_ttc = total_ht * (1 + taux_tva)
print(f"{quantite} x {produit} : {total_ttc:.2f} euros TTC")

# Le prix arrive sous forme de texte : on le convertit
prix_texte = "19.90"
prix_ht = float(prix_texte)
total_ht = quantite * prix_ht
total_ttc = total_ht * (1 + taux_tva)
print(f"{quantite} x {produit} : {total_ttc:.2f} euros TTC")
