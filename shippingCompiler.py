#Mini user interface 
print("Please add your customer's information below")

#Recieve entrys for customer
civicNum = input("Enter Civic Number: ")
streetName = input("Enter Street Name: ")
cityName = input("Enter City Name: ")
pvCode = input("Enter Province Code: ")
postalCode = input("Enter Postal Code: ")
custName = input("Enter Customer Name: ")

#Print customer information 
print()
print("Shipping to:")
print(custName)
print(civicNum, streetName)
print(cityName + ",", pvCode, postalCode)
