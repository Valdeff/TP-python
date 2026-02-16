class Entreprise:

    def __init__(self, nom, adresse, siret):
        self.nom = nom
        self.adresse = adresse
        
        # Vérification : SIRET = 14 chiffres strictement
        if len(siret) == 14 and siret.isdigit():
            self.siret = siret
        else:
            raise ValueError("Le numéro de SIRET doit contenir exactement 14 chiffres.")

    # 2. Définition de l'affichage avec print(objet)
    def __str__(self):
        return f"L'entreprise {self.nom}, ayant son siège social au {self.adresse}, possède le numéro de SIRET {self.siret}"


entreprise1 = Entreprise(
    "Test",
    "XX rue Elisabeth Lion,49000 Angers",
    "12345678901234"
)

print(entreprise1)

print(entreprise1.nom)

entreprise1.siret = "34545623348653"
print(entreprise1)
