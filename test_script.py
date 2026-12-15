"""Testar valideringen av kunder och registrets dubblettkontroll genom att skicka in
felaktiga kundvärden och fånga upp felen."""

from customer import CompanyCustomer, PrivateCustomer
from register import CustomerRegister, DuplicateCustomerError

# Testar om valideringen av e-post fungerar, genom att skicka in en e-postadress utan @, vilket bryter mot valideringsreglerna,
# och fångar sedan upp felet.
try:
    PrivateCustomer("C10001", "Anna", "annamail.se", "Lund", 1.0, False, "19900101")
except ValueError as error:
    print("Fångat fel:", error)

# Testar att valideringen av kundnamn fungerar genom att skicka in ett tomt värde, vilket bryter mot valideringsreglerna,
# och fångar sedan upp felet.
try:
    CompanyCustomer("C39290", "", "ekonomi@norrskendata.exemple", "Malmö", 2.5,
                    "62010", "2004-02-22", "556734-2190")
except ValueError as error:
    print("Fångat fel:", error)

# Testar att add stoppar dubbletter, genom att lägga till samma kund två gånger i kundlistan.
# add kastar då DuplicateCustomerError, och felet fångas upp.
register = CustomerRegister()
try:
    register.add(CompanyCustomer("C86989", "Crypto Coin AB", "compliance@cryptocoin.example", "Göteborg", 7.5,
                                 "64990", "2025-09-25", "559412-3387"))
    register.add(CompanyCustomer("C86989", "Crypto Coin AB", "compliance@cryptocoin.example", "Göteborg", 7.5,
                                 "64990", "2025-09-25", "559412-3387"))
except DuplicateCustomerError as error:
    print("Fångat fel:", error)
