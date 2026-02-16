"""Classe Revue
La classe Revue hérite également de la classe Document et a un attribut et une méthode spécifiques.
Attribut :
Numéro d'édition (numero_edition) de type int
Méthode emprunter :
Si la revue est disponible, affiche "La revue [titre] numéro [numero_edition] a été empruntée" et
change disponible à False
Sinon, affiche "La revue [titre] n'est pas disponible" """


from Document import Document

class Revue(Document):
#hérite également de la classe Document et a un attribut et une méthode spécifiques.
    def __init__(self, titre, auteur,annee_publication, numero_edition):
        super().__init__(titre, auteur,annee_publication,)
        self.__numero_edition = numero_edition
      
    

    @property 
    def numero_edition(self):
        return self.__numero_edition
    
    
    
    @numero_edition.setter 
    def numero_edition(self, value):
        if isinstance(value, int):
            self.__numero_edition = value
        else:
            raise ValueError(" Le numero d'edition doit être un nombre.")
        
    


    def emprunter(self,):
        if self.disponible:
            print("La revue " + str(self.titre) + " numéro "+ str(self.numero_edition) + " a été empruntée")
            
            self.disponible = False
       
        else:
            print("La revue" + self.titre + "n'est pas disponible")
            
        
       
