import math

FEATURES = [
    "type_voiture",
    "type_fruit",
    "couleur_rouge",
    "couleur_jaune",
    "sucre",
    "sportif",
]

def vec(*vals):
    return list(vals)

PRODUCTS = [
    {
        "id": 1,
        "nom": "Pomme verte",
        "type": "fruit",
        "vector": vec(
            0,
            1,
            0,
            1,
            0,
            1,
            0,
        )
    },
    {
        "id": 2,
        "nom": "Banane jaune",
        "type": "fruit",
        "vector": vec(
            0,
            1,
            0,
            0,
            1,
            1,
            0,
        )
    },
    {
        "id": 3,
        "nom": "Voiture rouge sportive",
        "type": "voiture",
        "vector": vec(
            1,
            0,
            1,
            0,
            0,
            0,
            1,
        )
    },
]

def cosine_similarity(v1, v2):
    dot = sum(a*b for a, b in zip(v1, v2))
    n1 = math.sqrt(sum(a*a for a in v1))
    n2 = math.sqrt(sum(b*b for b in v2))
    if n1 == 0 or n2 == 0:
        return 0.0
    return dot / (n1 * n2)

def add_vectors(v1, v2):
    return [a + b for a, b in zip(v1, v2)]

def normalize_vector(v):
    n = math.sqrt(sum(a*a for a in v))
    if n == 0:
        return v
    return [a / n for a in v]

global user_profile
user_profile = [0.0] * len(FEATURES)

def update_profile_from_text(text):
    text = text.lower()
    delta = [0.0] * len(FEATURES)

    if "voiture" in text:
        delta[FEATURES.index("type_voiture")] += 1.0
    if "fruit" in text:
        delta[FEATURES.index("type_fruit")] += 1.0
    if "rouge" in text:
        delta[FEATURES.index("couleur_rouge")] += 1.0
    if "vert" in text or "verte" in text:
        delta[FEATURES.index("couleur_vert")] += 1.0
    if "jaune" in text:
        delta[FEATURES.index("couleur_jaune")] += 1.0
    if "sucré" in text or "sucre" in text:
        delta[FEATURES.index("sucre")] += 1.0
    if "sport" in text or "sportive" in text:
        delta[FEATURES.index("sportif")] += 1.0
    else:
        return

    global user_profile
    user_profile = add_vectors(user_profile, delta)
    user_profile = normalize_vector(user_profile)

def recommend_similar_product(selected_product, products, user_profile=None):
    base_vec = selected_product["vector"]

    if user_profile is not None:
        combined = [(a + b) for a, b in zip(base_vec, user_profile)]
        base_vec = normalize_vector(combined)

    best_prod = None
    best_score = -1

    for p in products:
        if p["id"] == selected_product["id"]:
            continue
        score = cosine_similarity(base_vec, p["vector"])
        if score > best_score:
            best_score = score
            best_prod = p
    return best_prod, best_score

def recommend_from_profile(products, user_profile):
    scores = []
    for p in products:
        score = cosine_similarity(user_profile, p["vector"])
        scores.append((p, score))
    scores.sort(key=lambda x: x[1], reverse=True)
    return scores

def show_products():
    print("\n=== Catalogue ===")
    for p in PRODUCTS:
        print(f"{p['id']}. {p['nom']} ({p['type']})")
    print("=================\n")

def main():
    print("Mini-Amazon (fruits + voitures) avec similarité cosinus")
    print("Profil utilisateur initial :", user_profile)

    while True:
        print("\nOptions :")
        print("1. Voir les produits")
        print("2. Cliquer sur un produit (simuler un clic)")
        print("3. Écrire une préférence (ex: 'voiture rouge')")
        print("4. Voir recommandations basées sur mon profil")
        print("0. Quitter")

        choice = input("Ton choix : ").strip()

        if choice == "0":
            print("Bye !")
            break

        elif choice == "1":
            show_products()

        elif choice == "2":
            show_products()
            pid = input("ID du produit cliqué : ").strip()
            try:
                pid = int(pid)
            except ValueError:
                print("ID invalide.")
                continue

            selected = next((p for p in PRODUCTS if p["id"] == pid), None)
            if not selected:
                print("Produit introuvable.")
                continue

            print(f"\nTu as cliqué sur : {selected['nom']}")

            reco, score = recommend_similar_product(selected, PRODUCTS, user_profile)
            if reco:
                print(f"Produit recommandé (cosine + profil) : {reco['nom']} (score={score:.3f})")
            else:
                print("Aucune recommandation trouvée.")

        elif choice == "3":
            text = input("Écris ce que tu veux (ex: 'voiture rouge') : ")
            update_profile_from_text(text)
            print("Profil utilisateur mis à jour :", [round(x, 3) for x in user_profile])

        elif choice == "4":
            if sum(abs(x) for x in user_profile) == 0:
                print("Profil vide. Écris d'abord une préférence (option 3).")
                continue
            recos = recommend_from_profile(PRODUCTS, user_profile)
            print("\nRecommandations basées sur ton profil :")
            for p, s in recos:
                print(f"- {p['nom']} (score={s:.3f})")

        else:
            print("Choix invalide.")

if __name__ == "__main__":
    main()