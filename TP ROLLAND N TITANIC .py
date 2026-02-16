import csv

somme_ages = 0
nombre_ages = 0


total_par_classe = {}
survivants_par_classe = {}

passagers_par_bateau = {}




with open(r"D:\cours bootcamp cyber\6 - Python\TP\TP exo 1 à 3\titanic_survival.csv",
          newline='',
          encoding="utf-8") as fichier:
    
    lecteur = csv.DictReader(fichier)
    
    
    

    for ligne in lecteur:

      
        # moyenne d'âge
      
        if ligne["age"] == "":
            pass
        else:
            somme_ages = somme_ages + float(ligne["age"])
            nombre_ages = nombre_ages + 1


       
        # classe
       
        classe = ligne["pclass"]
        est_survivant = ligne["survived"]

        if classe not in total_par_classe:
            total_par_classe[classe] = 1

            if est_survivant == "1":
                survivants_par_classe[classe] = 1
            else:
                survivants_par_classe[classe] = 0

        else:
            total_par_classe[classe] = total_par_classe[classe] + 1

            if est_survivant == "1":
                survivants_par_classe[classe] = survivants_par_classe[classe] + 1
            else:
                pass


       
        # bateaux
     
        bateau = ligne["boat"]

        if bateau == "":
            pass
        else:
            if bateau not in passagers_par_bateau:
                passagers_par_bateau[bateau] = 1
            else:
                passagers_par_bateau[bateau] = passagers_par_bateau[bateau] + 1







#Moyenne d'âge
if nombre_ages == 0:
    print("Erreur pas d'information.")
else:
    moyenne_age = somme_ages / nombre_ages
    print("Moyenne d'âge :" + str(moyenne_age))


# Pourcentage de survie par classe de passager
print("Pourcentage de survie par classe :")

for classe in total_par_classe:
    total = total_par_classe[classe]
    survivants = survivants_par_classe[classe]

    if total == 0:
        pourcentage = 0
    else:
        pourcentage = (survivants / total) * 100

    print("Classe", classe, ":", pourcentage, "%")


# Le bateau de sauvetage
if passagers_par_bateau == {}:
    print("Aucun bateau enregistré")
else:
    bateau_max = max(passagers_par_bateau, key=passagers_par_bateau.get)
    print("Bateau ayant sauvé le plus de passagers :", bateau_max)
    print("Nombre de passagers sauvés :", passagers_par_bateau[bateau_max])