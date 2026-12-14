# TODO: docstring för modulen (vad som testas)

import unittest
from customer import PrivateCustomer, CompanyCustomer
from register import CustomerRegister, DuplicateCustomerError


class TestCustomerRegister(unittest.TestCase):
    # TODO: docstring

    def setUp(self):
        self.register = CustomerRegister()
        self.register.add(CompanyCustomer("C86989", "Crypto Coin AB", "compliance@cryptocoin.example",
                                          "Göteborg", 7.5, "64990", "2025-09-25", "559412-3387"))

    def test_add_stores_second_customer(self):  # testar att add sparar en ny kund i registret
        self.register.add(PrivateCustomer("C21457", "Elin Åkesson", "elin.akesson@mail.example",
                                          "Uppsala", 1.5, False, "19920314"))
        self.assertEqual(len(self.register.list_all()), 2)

    def test_find_by_name_matches_part_of_name(self):
        result = self.register.find_by_name("Coin")
        self.assertEqual(len(result), 1)

    def test_delete_customer_removes_customer(self):
        self.register.delete_customer("C86989")
        self.assertEqual(len(self.register.list_all()), 0)


if __name__ == "__main__":
    unittest.main()