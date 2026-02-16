""" Classe Livre
La classe Livre hérite de la classe Document et possède un attribut supplémentaire.
Attribut :
Nombre de pages (nb_pages) de type int
Méthode emprunter :
Si le livre est disponible, affiche "Le livre [titre] a été emprunté" et change disponible à False
Sinon, affiche "Le livre [titre] n'est pas disponible" """



from Document import Document

class Livre(Document):
    def __init__(self, titre, auteur, annee_publication, nb_pages):
        super().__init__(titre, auteur, annee_publication)
        self.nb_pages = nb_pages  

    @property
    def nb_pages(self):
        return self.__nb_pages

    @nb_pages.setter
    def nb_pages(self, value):
        if isinstance(value, int):
            self.__nb_pages = value
        else:
            raise ValueError("nb_pages doit être un nombre.")

    
    def emprunter(self):
        if self.disponible:
            print("Le livre " + str(self.titre) +" a été emprunté")
            self.disponible = False
        else:
            print("Le livre" + str(self.titre) + " n'est pas disponible")

