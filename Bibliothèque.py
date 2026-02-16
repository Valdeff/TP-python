""" Classe Bibliotheque
La classe Bibliotheque permet de gérer une collection de documents.
Attribut :
Nom de la bibliothèque
Catalogue (une liste vide par défaut qui contiendra les documents)
"""

from Livre import Livre
from Revue import Revue


class Bibliotheque:
    def __init__(self, nom):
        self.nom = nom
        self.catalogue = []
        
    def ajouter_document(self, document):
        self.catalogue.append(document)  
        
    
    def afficher_catalogue(self):
        for doc in self.catalogue:
            type_doc = doc.__class__.__name__
        print(str(type_doc), str(doc.auteur), str(doc.annee_publication), str(doc.disponible))
   
    
    def rechercher_par_auteur(self, nom_auteur):
        return [doc for doc in self.catalogue
           if doc.auteur.lower() == nom_auteur.lower()]
    
    
    def compter_disponibles(self):
       return sum(1 for doc in self.catalogue if doc.disponible)
       
    def documents_par_annee(self, annee):
        return [doc for doc in self.catalogue
            if doc.annee_publication == annee]
       
    def statistiques(self):
        nb_livres = sum(1 for doc in self.catalogue if isinstance(doc, Livre))
        nb_revues = sum(1 for doc in self.catalogue if isinstance(doc, Revue))

        total = len(self.catalogue)
        disponibles = self.compter_disponibles()

        pourcentage = 0
        if total > 0:
            pourcentage = (disponibles / total) * 100


"""    

Méthodes :
ajouter_document(document), ajoute un document au catalogue
afficher_catalogue(), affiche tous les documents du catalogue avec leurs informations
rechercher_par_auteur(nom_auteur), retourne une liste de tous les documents d'un auteur donné
compter_disponibles(), retourne le nombre de documents actuellement disponibles
documents_par_annee(annee), retourne une liste des documents publiés une année donnée

statistiques() parcourt le catalogue et affiche :
Le nombre total de livres
Le nombre total de revues
Le pourcentage de documents disponibles
"""