
#Recive entry for length of trip and fuel price
tripDist = float(input("Enter the distance of the trip (km): "))
fuelPrice = float(input("Enter Fuel price ($/L): "))

#Calculate tripCost using formula 
tripCost = tripDist * fuelPrice * (6.9 / 100)

#Print total trip fuel cost 
print() 
print("Total trip fuel cost: ", tripCost)
