BOUTIQUE = "ALIMENTATION AL BARAKA"
TAUX_REMISE = 5
LARGEUR = 36

client = input("Nom du client : ").strip().title()
article = input("Article : ").strip().upper()
prix = int(input("Prix unitaire (FCFA) : "))
quantite = int(input("Quantité : "))

brut = prix * quantite
remise = brut * TAUX_REMISE // 100
net = brut - remise

prix_txt = f"{prix:,} FCFA".replace(",", " ")
brut_txt = f"{brut:,} FCFA".replace(",", " ")
remise_txt = f"{remise:,} FCFA".replace(",", " ")
net_txt = f"{net:,} FCFA".replace(",", " ")
print("=" * LARGEUR)
print(f" {BOUTIQUE}")
print("=" * LARGEUR)
print(f"Client : {client}")
print("-" * LARGEUR)
print(f"Article : {article}")
print(f"{'Prix unitaire :':<20}{prix_txt:>16}")
print(f"{'Quantité :':<20}{quantite:>16}")
print(f"{'Montant brut :':<20}{brut_txt:>16}")
print(f"{f'Remise ({TAUX_REMISE} %) :':<20}{remise_txt:>16}")
print("-" * LARGEUR)
print(f"{'NET À PAYER :':<20}{net_txt:>16}")
print("=" * LARGEUR)
print(" Jazakoumoullahou Khayran !")
