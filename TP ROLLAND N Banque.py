class Client:

    def __init__(self, nom, prenom, adresse, nir):
        self.nom = nom
        self.prenom = prenom
        self.adresse = adresse
        self.nir = nir

    #       nom      
    @property
    def nom(self):
        return self._nom

    @nom.setter
    def nom(self, valeur):
        if len(valeur) < 2:
            raise ValueError("Le nom doit contenir au moins 2 caractères.")
        self._nom = valeur

    #  prenom 
    @property
    def prenom(self):
        return self._prenom

    @prenom.setter
    def prenom(self, valeur):
        if len(valeur) < 2:
            raise ValueError("Le prénom doit contenir au moins 2 caractères.")
        self._prenom = valeur

    #  adresse     
    @property
    def adresse(self):
        return self._adresse

    @adresse.setter
    def adresse(self, valeur):
        if len(valeur) < 2:
            raise ValueError("L'adresse doit contenir au moins 2 caractères.")
        self._adresse = valeur


    # numéro de sécurité sociale (NIR)     
    @property
    def nir(self):
        return self._nir

    @nir.setter
    def nir(self, valeur):
        if len(valeur) == 15 and valeur.isdigit():
            self._nir = valeur
        else:
            raise ValueError("Le NIR doit contenir exactement 15 chiffres.")
        
        #
        #
        #
        #
        
import random
import string
from datetime import datetime


class CompteBancaire:

    _somme_totale = 0.0  

    def __init__(self, date_creation, client=None, solde=0.0):

        if not isinstance(date_creation, datetime):
            raise ValueError("La date doit être de type datetime.")

        self.date_creation = date_creation
        self.client = client
        self.solde = float(solde)


        # random id
        lettres = ''.join(random.choices(string.ascii_uppercase, k=4))
        date_formattee = date_creation.strftime("%d%m%Y")
        self.identifiant = lettres + date_formattee


    
        CompteBancaire._somme_totale += self.solde


    # Propriété statique
    @staticmethod
    def somme_totale_soldes():
        return CompteBancaire._somme_totale


    # Méthode magique d'égalité
    def __eq__(self, autre):
        if isinstance(autre, CompteBancaire):
            return self.solde == autre.solde
        return False
    
     #
        #
        #
        #
    
# Création d'un client
client1 = Client(
    "Dupont",
    "Jean",
    "10 rue de Paris",
    "123456789012345"
)


# Création de deux comptes
compte1 = CompteBancaire(datetime(2024, 5, 26), client1, 1000.0)
compte2 = CompteBancaire(datetime(2024, 5, 26), None, 1000.0)


# Affichage des identifiants
print("Identifiant compte 1 :", compte1.identifiant)
print("Identifiant compte 2 :", compte2.identifiant)


# Test d'égalité
print("Les comptes sont-ils égaux ?", compte1 == compte2)


# Solde total
print("Somme totale des soldes :", CompteBancaire.somme_totale_soldes())


