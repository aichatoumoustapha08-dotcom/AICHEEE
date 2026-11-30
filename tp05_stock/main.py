type Article = tuple[str, int, int]


def creer_stock_initial() -> list[Article]:
    return [
        ("riz", 600, 40),
        ("sucre", 850, 25),
        ("huile", 1500, 3),
        ("lait", 500, 18),
        ("savon", 350, 60),
        ("farine", 700, 4),
    ]


def afficher_stock(stock: list[Article]) -> None:
    print(f"{'N°':>3}  {'Article':<12}{'Prix':>8}{'Qté':>6}{'Valeur':>10}")
    for numero, (nom, prix, quantite) in enumerate(stock, start=1):
        print(f"{numero:>3}  {nom:<12}{prix:>8}{quantite:>6}{prix * quantite:>10}")


def valeur_totale(stock: list[Article]) -> int:
    return sum(prix * quantite for _, prix, quantite in stock)


def articles_a_commander(stock: list[Article], seuil: int) -> list[str]:
    return [nom for nom, _, quantite in stock if quantite < seuil]


def trier_par_valeur(stock: list[Article]) -> list[Article]:
    return sorted(stock, key=lambda article: article[1] * article[2], reverse=True)


def chercher(stock: list[Article], nom: str) -> int | None:
    for position, article in enumerate(stock):
        if article[0].lower() == nom.lower():
            return position
    return None


def ajouter_article(stock: list[Article], article: Article) -> None:
    if chercher(stock, article[0]) is None:
        stock.append(article)


def vendre(stock: list[Article], nom: str, quantite: int) -> bool:
    position = chercher(stock, nom)
    if position is None:
        return False
    nom_stock, prix, disponible = stock[position]
    if quantite <= 0 or quantite > disponible:
        return False
    stock[position] = (nom_stock, prix, disponible - quantite)
    return True


def saisir_entier(message: str) -> int:
    while True:
        texte = input(message).strip()
        if texte.isascii() and texte.isdigit():
            return int(texte)
        print("Entier positif attendu.")


def afficher_menu() -> None:
    print()
    print("1. Afficher le stock")
    print("2. Afficher le stock trié par valeur")
    print("3. Lister les articles à commander")
    print("4. Enregistrer une vente")
    print("5. Ajouter un article")
    print("6. Quitter")


def main() -> None:
    stock = creer_stock_initial()
    while True:
        afficher_menu()
        choix = input("Choix : ").strip()
        match choix:
            case "1":
                afficher_stock(stock)
                print(f"Valeur totale : {valeur_totale(stock)} FCFA")
            case "2":
                afficher_stock(trier_par_valeur(stock))
            case "3":
                seuil = saisir_entier("Seuil : ")
                a_commander = articles_a_commander(stock, seuil)
                print(", ".join(a_commander) or "Aucun article à commander.")
            case "4":
                nom = input("Article : ").strip()
                quantite = saisir_entier("Quantité : ")
                if vendre(stock, nom, quantite):
                    print("Vente enregistrée.")
                else:
                    print("Vente impossible : article inconnu ou stock insuffisant.")
            case "5":
                nom = input("Nom : ").strip()
                prix = saisir_entier("Prix unitaire : ")
                quantite = saisir_entier("Quantité : ")
                ajouter_article(stock, (nom, prix, quantite))
            case "6":
                break
            case _:
                print("Choix inconnu.")


if __name__ == "__main__":
    main()
