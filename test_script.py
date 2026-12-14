# TODO: docstring för modulen (vad skriptet visar)

from customer import CompanyCustomer, PrivateCustomer
from register import CustomerRegister, DuplicateCustomerError


try:
    PrivateCustomer("C10001", "Anna", "annamail.se", "Lund", 1.0, False, "19900101")
except ValueError as error:
    print("Fångat fel:", error)

try:
    CompanyCustomer("C39290", "", "ekonomi@norrskendata.exemple", "Malmö", 2.5,
                    "62010", "2004-02-22", "556734-2190")
except ValueError as error:
    print("Fångat fel:", error)

register = CustomerRegister()
try:
    register.add(CompanyCustomer("C86989", "Crypto Coin AB", "compliance@cryptocoin.example", "Göteborg", 7.5,
                                 "64990", "2025-09-25", "559412-3387"))
    register.add(CompanyCustomer("C86989", "Crypto Coin AB", "compliance@cryptocoin.example", "Göteborg", 7.5,
                                 "64990", "2025-09-25", "559412-3387"))
except DuplicateCustomerError as error:
    print("Fångat fel:", error)
