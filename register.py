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
        return list(self._customers)  # returnerar en kopia av kundlistan till den som anropar (här main.py)

    def save_csv(self, path):
        """Save all customers to a CSV file with a header row."""
        with open(path, "w", encoding="utf-8", newline="") as file:  # opens the CSV file for writing
            writer = csv.writer(file)  # creates a csv writer and saves it in the variable "writer"
            writer.writerow(["customer_type", "customer_id", "name", "email", "city", "risk_rating",
                             "is_pep", "personal_id",
                             "sni_code", "incorporation_date", "org_number"])  # writes one row (the header)
            for customer in self._customers:  # loops through all customers in the register
                if customer.label() == "privat":
                    row = [customer.label(), customer.customer_id, customer.name, customer.email,
                           customer.city, customer.risk_rating,
                           customer.is_pep, customer.personal_id,
                           "", "", ""]
                elif customer.label() == "företag":
                    row = [customer.label(), customer.customer_id, customer.name, customer.email,
                           customer.city, customer.risk_rating,
                           "", "",
                           customer.sni_code, customer.incorporation_date, customer.org_number]
                writer.writerow(row)  # writes this customer's row (runs once per customer)