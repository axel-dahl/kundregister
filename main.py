from customer import PrivateCustomer, CompanyCustomer #importerar PrivateCustomer subklassen och CompanyCustomer subklassen från customer.py
from register import CustomerRegister #importerar CustomerRegister klassen från register.py
import csv

register=CustomerRegister() # raden skapar ett objekt av klassen CustomerRegister och ger den namnet register
register.add(PrivateCustomer("C87593", "Sofia Martinez", "martinez@mail.exemple", "Värnamo", 2.0, False, "19850101"))
register.add(PrivateCustomer("C58834", "Liam Oconnor", "liamoconnor@mail.exemple", "Umeå", 5.0, True, "19750101"))
register.add(CompanyCustomer("C86989", "Crypto Coin AB", "compliance@cryptocoin.example", "Göteborg", 7.5, "64990", "2025-09-25", "559412-3387"))
register.add(CompanyCustomer("C39290", "Norrsken Data AB", "ekonomi@norrskendata.exemple", "Malmö", 2.5, "62010", "2004-02-22", "556734-2190"))
# Objekt skickas in (konkret kund) som sparas i registret

# this part creates a list of the objekts and writes into the CSV file
with open("kunder.csv", "w", encoding="utf-8", newline="") as file: # "with open" opens CSV from writing
    writer = csv.writer(file) # creates a csv writer and saves it in the variable "writer"
    writer.writerow(["customer_type","customer_id", "name", "email", "city", "risk_rating",
                      "is_pep", "personal_id",
                      "sni_code", "incorporation_date", "org_number"]) #writes one row (the header)
    for customer in register.list_all(): # a loop runs int the register of oll customers
        if customer.label() == "privat":
          row = [customer.label(), customer.customer_id, customer.name, customer.email, customer.city,
               customer.risk_rating, customer.is_pep, customer.personal_id,
               "", "", ""]
        elif customer.label() == "företag":
           row = [customer.label(), customer.customer_id, customer.name, customer.email, customer.city,
                customer.risk_rating,"", "", customer.sni_code, customer.incorporation_date, customer.org_number]# row creates list with all the customers values
        writer.writerow(row) # writes one customer row every loop
with open("kunder.csv", encoding="utf-8", newline="") as file: # "With open" makes the CSV file available for reading
    reader = csv.reader(file) # creates a csv reader and saces it in the variable "reader"
    header = next(reader) # Saves the header in the header variable
    print("Header:", header) #prints the header one time
    
    for row in reader: 
       print(row[0], row[1], row[4])# a loop that loops through the CSV file and prints the customer segment, the ID and and city for each customer

