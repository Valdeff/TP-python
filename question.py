from Bibliothèque import Bibliotheque
from Livre import Livre
from Revue import Revue




biblio = Bibliotheque("Bibliothèque Municipale")


#2
Livre1 = Livre("XXXX", "Dupont", 2022, 300)
#Livre1.nb_pages = 300

Livre2 = Livre("AAAAAA", "Martin", 2021, 450)
#Livre2.nb_pages = 450

Livre3 = Livre("ZZZZZZZZ", "Durand", 2019, 280)
#Livre3.nb_pages = 280

revue1 = Revue("YUUI", "Georges", 2024, 152)
revue2 = Revue("TOTO", "Martin", 2023, 45)


# 3
biblio.ajouter_document(Livre1)
biblio.ajouter_document(Livre2)
biblio.ajouter_document(Livre3)
biblio.ajouter_document(revue1)
biblio.ajouter_document(revue2)


# 4
print(" Catalogue complet ")
biblio.afficher_catalogue()


# 5
print("Emprunts ")
Livre1.emprunter()
revue1.emprunter()
Livre2.emprunter()


# 6
print("Documents disponibles :", biblio.compter_disponibles())


# 7
print("Documents de l'auteur Martin ")
resultats = biblio.rechercher_par_auteur("Martin")

for doc in resultats:
    print(doc.titre , str(doc.annee_publication))


# 8
print("Documents publiés après 2020 ")
for doc in biblio.catalogue:
    if doc.annee_publication > 2020:
        print(doc.titre , str(doc.annee_publication))


# 9
total_pages = 0
nb_Livres = 0

for doc in biblio.catalogue:
    if isinstance(doc, Livre):
        total_pages += doc.nb_pages
        nb_Livres += 1

if nb_Livres > 0:
    moyenne = total_pages / nb_Livres
    print("Moyenne du nombre de pages des Livres :" , moyenne)
else:
    print("Aucun Livre dans le catalogue.")
