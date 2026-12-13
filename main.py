from customer import PrivateCustomer, CompanyCustomer #importerar PrivateCustomer subklassen och CompanyCustomer subklassen från customer.py
from register import CustomerRegister #importerar CustomerRegister klassen från register.py
import csv

register=CustomerRegister() # raden skapar ett objekt av klassen CustomerRegister och ger den namnet register
register.add(PrivateCustomer("C87593", "Sofia Martinez", "martinez@mail.exemple", "Värnamo", 2.0, False, "19850101"))
register.add(PrivateCustomer("C58834", "Liam Oconnor", "liamoconnor@mail.exemple", "Umeå", 5.0, True, "19750101"))
register.add(PrivateCustomer("C21457", "Elin Åkesson", "elin.akesson@mail.example", "Uppsala", 1.5, False, "19920314"))
register.add(PrivateCustomer("C64102", "Mohammed Rahimi", "m.rahimi@mail.example", "Örebro", 3.5, False, "19880722"))
register.add(PrivateCustomer("C79831", "Karin Lindqvist", "karin.lindqvist@mail.example", "Stockholm", 6.5, True, "19631105"))
register.add(CompanyCustomer("C86989", "Crypto Coin AB", "compliance@cryptocoin.example", "Göteborg", 7.5, "64990", "2025-09-25", "559412-3387"))
register.add(CompanyCustomer("C39290", "Norrsken Data AB", "ekonomi@norrskendata.exemple", "Malmö", 2.5, "62010", "2004-02-22", "556734-2190"))
register.add(CompanyCustomer("C35560", "Bergström Bygg AB", "info@bergstrombygg.example", "Västerås", 6.0, "41200", "2019-04-11", "559203-4471"))
register.add(CompanyCustomer("C48219", "Smakfullt Restaurang AB", "kontakt@smakfullt.example", "Linköping", 5.0, "56101", "2016-08-30", "559061-2284"))
register.add(CompanyCustomer("C90374", "Nordbok Redovisning AB", "ekonomi@nordbok.example", "Lund", 1.5, "69201", "2008-01-15", "556748-9902"))
# Objekt skickas in (konkret kund) som sparas i registret

#register.save_csv("kunder.csv") 

new_register = CustomerRegister()
new_register.load_csv("kunder.csv")

#for customer in new_register.list_all():
    #print(customer)

#result = register.find_by_name("Coin")

#print(result)

register.delete_customer("C87593")       # Sofia exists → no message
print(len(register.list_all()))          # 9
register.delete_customer("C00000")       # doesn't exist → the message

