SEUIL_GRANDE_REMISE = 50_000
SEUIL_PETITE_REMISE = 20_000
FRAIS_MOBILE_POURCENT = 1


def calculer_taux_remise(montant: int) -> float:
    if montant >= SEUIL_GRANDE_REMISE:
        return 0.10
    if montant >= SEUIL_PETITE_REMISE:
        return 0.05
    return 0.0


def calculer_remise(montant: int) -> int:
    pourcentage = round(calculer_taux_remise(montant) * 100)
    return montant * pourcentage // 100


def calculer_frais(net: int, mode: str) -> int:
    if mode == "M":
        return net * FRAIS_MOBILE_POURCENT // 100
    return 0


def formater_montant(montant: int) -> str:
    return f"{montant:,} FCFA".replace(",", " ")


def saisir_entier_positif(message: str) -> int:
    while True:
        texte = input(message).strip()
        if texte.isascii() and texte.isdigit() and int(texte) > 0:
            return int(texte)
        print("Saisissez un entier strictement positif.")


def saisir_mode_paiement() -> str:
    while True:
        mode = input("Mode de paiement (E/M/C) : ").strip().upper()
        if mode in ("E", "M", "C"):
            return mode
        print("Réponse invalide.")


def afficher_ligne(article: str, quantite: int, prix_unitaire: int) -> None:
    montant = quantite * prix_unitaire
    print(f"{article:<20}{quantite:>6}{prix_unitaire:>10}{montant:>12}")


def afficher_recapitulatif(
    nombre: int, brut: int, remise: int, frais: int, a_payer: int
) -> None:
    print("-" * 40)
    print(f"{"Nombre d'articles":<20}{nombre:>20}")
    print(f"{'Montant brut':<20}{formater_montant(brut):>20}")
    print(f"{'Remise':<20}{formater_montant(remise):>20}")
    print(f"{'Frais':<20}{formater_montant(frais):>20}")
    print(f"{'Net à payer':<20}{formater_montant(a_payer):>20}")


def main() -> None:
    total = 0
    nombre = 0
    while True:
        article = input("Article (vide pour terminer) : ").strip()
        if article == "":
            break
        prix = saisir_entier_positif("Prix unitaire : ")
        quantite = saisir_entier_positif("Quantité : ")
        afficher_ligne(article, quantite, prix)
        total += prix * quantite
        nombre += 1
    if nombre == 0:
        print("Aucun article saisi.")
        return

    remise = calculer_remise(total)
    net = total - remise
    mode = saisir_mode_paiement()
    frais = calculer_frais(net, mode)
    if mode == "C":
        print("Montant inscrit au cahier du client.")
    afficher_recapitulatif(nombre, total, remise, frais, net + frais)


if __name__ == "__main__":
    main()
