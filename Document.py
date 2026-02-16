"""Classe Document
La classe Abstraite Document doit avoir les caractéristiques suivantes.
Attributs :
Titre
Auteur
Annee_publication
Disponible (avec une valeur par défaut de True)
Méthodes :
emprunter, ABSTRAITE, permet de gérer l'emprunt du document
retourner, qui remet l'attribut disponible à True
La méthode abstraite emprunter devra être implémentée dans les classes filles Livre et Revue"""

from abc import ABC, abstractmethod


class Document(ABC):
    
    def __init__(self, titre, auteur, annee_publication):
        self.titre = titre
        self.auteur = auteur
        self.annee_publication = annee_publication
        self.disponible = True
            
    
    
    @property
    def titre(self):
        return self.__titre
    
    @property
    def auteur(self): 
        return self.__auteur
    
    @property 
    def annee_publication(self):
        return self.__annee_publication 
    
    @property
    def disponible(self):
        return self.__disponible
    
    
    
    
    
    @titre.setter
    def titre (self, value):
        if isinstance(value, str):
            self.__titre = value
        else:
            raise ValueError(" Le titre doit etre une chaine de caractère.")
        
        
    @auteur.setter
    def auteur (self, value):
        if isinstance(value, str):
            self.__auteur = value
        else:
            raise ValueError(" L'auteur doit etre une chaine de caractère.")
        
        
        
    @annee_publication.setter
    def annee_publication (self, value):
        if isinstance(value, int):
            self.__annee_publication = value
        else:
            raise ValueError(" L'annee de publication doit etre un nombre.")
        
   
    
    
    @disponible.setter 
    def disponible(self, value):
        if isinstance(value, bool):
            self.__disponible = value
        else:
            raise ValueError(" Disponible doit etre egal a True ou False.")
    
    
    
    
    
    @abstractmethod
    def emprunter(self):
        pass    
        
   
    def retourner (self):
        self.__disponible =  True
    