def trouver_maximum(liste):
    """
    Cette fonction prend une liste de nombres
    et retourne le plus grand nombre.
    """
    if not liste:
        return None

    maximum = liste[0]
    for nombre in liste:
        if nombre > maximum:
            maximum = nombre
    return maximum


# Exemple de test
if __name__ == "__main__":
    nombres = [3, 7, 2, 9, 4]
    print("Le maximum est :", trouver_maximum(nombres))
