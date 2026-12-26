le_nom_du_client= input(f"Quel est le nom de votre client?")
le_nom_du_jeu_vidéo= input(f"Quel est le nom du jeu vidéo souhaitée?")
le_prix_du_jeu_vidéo= float(input(f"Quel est le prix du jeu vidéo souhaitée?"))
la_quantité_souhaitée= float(input(f"Quelle est la quantité souhaitée?"))
le_montant_donné_par_le_client= float(input(f"Combien le client a vous donné?")) 
if (le_prix_du_jeu_vidéo * la_quantité_souhaitée) >= 500 :
    le_prix_total = le_prix_du_jeu_vidéo*la_quantité_souhaitée-le_prix_du_jeu_vidéo*10/100
else :
    le_prix_total = le_prix_du_jeu_vidéo * la_quantité_souhaitée
print(f"le prix total commandé par Mr. {le_nom_du_client} du {le_nom_du_jeu_vidéo} est de: {le_prix_total} dirhams")
print(f"le montant donné par Mr. {le_nom_du_client} est de: {le_montant_donné_par_le_client} dirhams")
print(f"la monnnaie à rendre à Mr {le_nom_du_client} est de : {le_montant_donné_par_le_client-le_prix_total} ")