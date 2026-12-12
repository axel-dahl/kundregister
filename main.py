from customer import PrivateCustomer, CompanyCustomer #importerar PrivateCustomer subklassen och CompanyCustomer subklassen från customer.py
from register import CustomerRegister #importerar CustomerRegister klassen från register.py
import csv

register=CustomerRegister() # raden skapar ett objekt av klassen CustomerRegister och ger den namnet register
register.add(PrivateCustomer("C87593", "Sofia Martinez", "martinez@mail.exemple", "Värnamo", 2.0, False, "19850101"))
register.add(PrivateCustomer("C58834", "Liam Oconnor", "liamoconnor@mail.exemple", "Umeå", 5.0, True, "19750101"))
register.add(CompanyCustomer("C86989", "Crypto Coin AB", "compliance@cryptocoin.example", "Göteborg", 7.5, "64990", "2025-09-25", "559412-3387"))
register.add(CompanyCustomer("C39290", "Norrsken Data AB", "ekonomi@norrskendata.exemple", "Malmö", 2.5, "62010", "2004-02-22", "556734-2190"))

# Objekt skickas in (konkret kund) som sparas i registret

for customer in register.list_all():
   # print(customer.label(), customer)
   #  print(customer.name)
   row=[customer.customer_id, customer.name, customer.email, customer.city]
   print(row)
with open("kunder.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(row)

with open("kunder.csv", encoding="utf-8", newline="") as file:
    reader = csv.reader(file)
    header = next(reader)
    print("Rubrik:", header)
    for row in reader:
        print(row[1], row[4])


 # Kunderna skapas här i main.py som objekt av klasserna
# PrivateCustomer och CompanyCustomer (ritningarna finns i customer.py).
# add() lägger in varje kundobjekt i registrets lista.
# list_all() returnerar en kopia av listan med alla kunder.
# Loopen går igenom kunderna en i taget och skriver ut
# typen med label() och resten av texten via __str__.
