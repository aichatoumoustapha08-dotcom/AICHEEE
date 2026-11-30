SEUIL_GRANDE_REMISE = 50_000
SEUIL_PETITE_REMISE = 20_000
TAUX_GRANDE_REMISE = 10
TAUX_PETITE_REMISE = 5
TAUX_FRAIS_MOBILE = 1

total = 0
nombre = 0

while True:
    nom = input("Article (vide pour terminer) : ").strip()
    if nom == "":
        break
    prix = int(input("Prix unitaire : "))
    quantite = int(input("Quantité : "))
    if prix <= 0 or quantite <= 0:
        print("Prix ou quantité invalide : article ignoré.")
        continue
    montant = prix * quantite
    total += montant
    nombre += 1
    print(f"{nom:<20}{quantite:>6}{prix:>10}{montant:>12}")

if nombre == 0:
    print("Aucun article saisi.")
else:
    if total >= SEUIL_GRANDE_REMISE:
        taux = TAUX_GRANDE_REMISE
    elif total >= SEUIL_PETITE_REMISE:
        taux = TAUX_PETITE_REMISE
    else:
        taux = 0
    remise = total * taux // 100
    net = total - remise

    mode = ""
    while mode not in ("E", "M", "C"):
        mode = input("Mode de paiement (E/M/C) : ").strip().upper()

    frais = 0
    match mode:
        case "E":
            pass
        case "M":
            frais = net * TAUX_FRAIS_MOBILE // 100
        case "C":
            print("Montant inscrit au cahier du client.")

    print("-" * 40)
    print(f"Nombre d'articles : {nombre}")
    print(f"Montant brut      : {total} FCFA")
    print(f"Remise            : {remise} FCFA")
    print(f"Frais             : {frais} FCFA")
    print(f"Net à payer       : {net + frais} FCFA")
