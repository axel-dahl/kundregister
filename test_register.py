"""Testar metoderna add, find_by_name och delete_customer i CustomerRegister,
genom att använda unittest som är inbyggt i Python.
PrivateCustomer och CompanyCustomer används för att skapa kunderna som testas."""

import unittest
from customer import PrivateCustomer, CompanyCustomer
from register import CustomerRegister, DuplicateCustomerError


class TestCustomerRegister(unittest.TestCase):
    """Testklass för CustomerRegister. Ärver från unittest.TestCase och får därifrån
    assert-metoder som assertEqual. Alla metoder som börjar med test_ körs automatiskt
    av unittest, och setUp körs före varje test."""
    def setUp(self):    
        # Körs automatiskt före varje test. Ett nytt, tomt kundregister sparas i self.register. 
        # self.register har alla metoder som finns i CustomerRegister
        # och en företagskund läggs in, så att varje test börjar från samma läge
        # och testerna inte påverkar varandra.
        self.register = CustomerRegister()
        self.register.add(CompanyCustomer("C86989", "Crypto Coin AB", "compliance@cryptocoin.example",
                                          "Göteborg", 7.5, "64990", "2025-09-25", "559412-3387"))

    def test_add_stores_second_customer(self):  
        # Kontrollerar om add-metoden fungerar.
        # Lägger till ett till kundobjekt i self.register via add-metoden.
        # Genom assertEqual kontrolleras det om längden på registret är två
        # (en kund från setUp + den nya), vilket innebär att add-metoden fungerar.
        # Om den inte är två har testet misslyckats.
        self.register.add(PrivateCustomer("C21457", "Elin Åkesson", "elin.akesson@mail.example",
                                          "Uppsala", 1.5, False, "19920314"))
        self.assertEqual(len(self.register.list_all()), 2)

    def test_find_by_name_matches_part_of_name(self):
        # find_by_name-metoden testkörs.
        # "Coin" skickas in i metoden, som loopar igenom kundlistan.
        # Om en kund vars namn innehåller texten finns i listan, läggs hela kunden till i en ny lista.
        # Genom assertEqual kontrolleras det att listans längd är 1: registret har bara Crypto Coin AB
        # från setUp, och "Coin" är bara en del av namnet. Det visar att en del av namnet räcker för träff.

        result = self.register.find_by_name("Coin")
        self.assertEqual(len(result), 1)

    def test_delete_customer_removes_customer(self):
        # Kontrollerar om delete_customer-metoden fungerar.
        # Kund-id:t för kunden som lades till i setUp skickas in i metoden.
        # Registret hade bara den kunden, så assertEqual kontrollerar att längden på listan är noll,
        # vilket bekräftar att kunden togs bort och att metoden fungerar.
        self.register.delete_customer("C86989")
        self.assertEqual(len(self.register.list_all()), 0)


if __name__ == "__main__":
    unittest.main()