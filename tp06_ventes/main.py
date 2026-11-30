type Vente = tuple[str, str, str, int, int]


def creer_ventes() -> list[Vente]:
    return [
        ("lundi", "Oumarou", "riz", 5, 600),
        ("lundi", "Mariama", "sucre", 2, 850),
        ("mardi", "Oumarou", "huile", 1, 1500),
        ("mardi", "Farida", "riz", 10, 600),
        ("mercredi", "Mariama", "riz", 3, 600),
        ("mercredi", "Oumarou", "sucre", 4, 850),
        ("jeudi", "Hamza", "lait", 6, 500),
        ("jeudi", "Farida", "huile", 2, 1500),
        ("vendredi", "Oumarou", "lait", 2, 500),
        ("vendredi", "Mariama", "huile", 1, 1500),
    ]


def chiffre_par_article(ventes: list[Vente]) -> dict[str, int]:
    resultat: dict[str, int] = {}
    for _, _, article, quantite, prix in ventes:
        resultat[article] = resultat.get(article, 0) + quantite * prix
    return resultat


def chiffre_par_client(ventes: list[Vente]) -> dict[str, int]:
    resultat: dict[str, int] = {}
    for _, client, _, quantite, prix in ventes:
        resultat[client] = resultat.get(client, 0) + quantite * prix
    return resultat


def articles_par_client(ventes: list[Vente]) -> dict[str, list[str]]:
    achats: dict[str, set[str]] = {}
    for _, client, article, _, _ in ventes:
        achats.setdefault(client, set()).add(article)
    return {client: sorted(articles) for client, articles in achats.items()}


def clients_du_jour(ventes: list[Vente], jour: str) -> set[str]:
    return {client for jour_vente, client, *_ in ventes if jour_vente == jour}


def clients_fideles(ventes: list[Vente], jours: list[str]) -> set[str]:
    ensembles = [clients_du_jour(ventes, jour) for jour in jours]
    if not ensembles:
        return set()
    return set.intersection(*ensembles)


def ventes_importantes(ventes: list[Vente]) -> list[Vente]:
    return [vente for vente in ventes if vente[3] * vente[4] > 3000]


def articles_vendus(ventes: list[Vente]) -> set[str]:
    return {vente[2] for vente in ventes}


def prix_par_article(ventes: list[Vente]) -> dict[str, int]:
    return {vente[2]: vente[4] for vente in ventes}


def meilleur_client(ventes: list[Vente]) -> str:
    totaux = chiffre_par_client(ventes)
    return max(totaux, key=lambda client: totaux[client])


def main() -> None:
    ventes = creer_ventes()

    print("Chiffre d'affaires par article")
    chiffres = chiffre_par_article(ventes)
    classement = sorted(chiffres.items(), key=lambda paire: paire[1], reverse=True)
    for article, montant in classement:
        print(f"  {article:<10}{montant:>8} FCFA")

    meilleur = meilleur_client(ventes)
    depense = chiffre_par_client(ventes)[meilleur]
    print(f"Meilleur client : {meilleur} ({depense} FCFA)")

    print("Articles achetés par client")
    for client, articles in articles_par_client(ventes).items():
        print(f"  {client:<10}{', '.join(articles)}")

    fideles = clients_fideles(ventes, ["lundi", "mardi", "mercredi"])
    print(f"Clients venus lundi, mardi et mercredi : {', '.join(sorted(fideles))}")


if __name__ == "__main__":
    main()
