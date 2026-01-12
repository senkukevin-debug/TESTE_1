name = input("votre nom")
print(name)
username = input("votre prenom")
print(username)
age = int(input("entrez votre age "))
print(age)
sexe = input("votre sexe")
print(sexe)
if sexe>=18:
    print("vous ète majeur monsieur" + name)
else:
    print("accès refusé")