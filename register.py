from customer import Customer #Importerar Customerklassen från customer.py
import csv

class DuplicateCustomerError(Exception):
     """Kastas när ett kund-id redan finns i registret."""
     def __init__(self, customer_id):
        self.customer_id = customer_id
        super().__init__(f" Kund ID:{customer_id}, finns redan.")
          
        
class CustomerRegister:
    def __init__(self):
        self._customers =[]     # varje nytt register startar med en tom kundlista

    def add(self, customer):
        if not isinstance(customer, Customer): # kollar att objektet är en kund (Customer eller en subklass)
            raise TypeError("Registret tar bara kunder") # # om det inte är en kund stoppas det med TypeError

        for existing in self._customers: ## En loop körs som kollar om det nya Kund id som läggs till redan finns
            if existing.customer_id == customer.customer_id: # Är kund ID som försöker lägga till samma som redan finns?
                raise DuplicateCustomerError(customer.customer_id) # Om kund redan finns kasta till DuplicateCustomerError
        self._customers.append(customer) # om det är en kund läggs den till i listan



    def list_all(self):
        return list(self._customers) # returnerar en kopia av kundlistan till den som anropar (här main.py)


    