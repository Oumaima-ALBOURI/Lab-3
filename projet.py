
print("les reduction :\n Réduction de 10% pour les étudiants. \n Réduction de 15% pour les clients fidèles (fidélité >= 5 ans).\n Réduction supplémentaire de 5€ si le prix initial dépasse 100€. \n Les réductions ne peuvent pas faire passer le prix en dessous de 0.")

prix_initial = float(input("Prix du produit (€) : "))
reduction = 0.0
statut = input("Êtes-vous étudiant ? (o/n) ")
fidelite = int (input("Fidélité (en années) : "))
if statut == "o":
    print("Réduction étudiant : 10% ")
    reduction += prix_initial * 0.10 
elif fidelite >= 5:
    print("Réduction pour les clients fideles :15%")
    reduction += prix_initial * 0.15 
elif prix_initial > 100:
    print("Réduction supplémentaire de 5€")
    reduction += 5.0 
else :
    print("0 Réduction ")
prix_final = prix_initial - reduction
if prix_final < 0:
    prix_final = 0.0
print(f"Réduction totale : {reduction:.2f} €")
print(f"Prix final : {prix_final:.2f} €")