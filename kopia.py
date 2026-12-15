"""Filen innehåller två klasser: DuplicateCustomerError och CustomerRegister.
Registret lägger till kunder i listan och validerar så att inga dubbletter förekommer.
Det kan lista alla kunder, spara registret till en CSV-fil och läsa in kunderna från CSV-filen.
Registret kan också ta bort kunder och hitta kunder genom att söka på namn.
"""

from customer import Customer, PrivateCustomer, CompanyCustomer
import csv


class DuplicateCustomerError(Exception):
    """Kastas när ett kund-id redan finns i registret."""

    def __init__(self, customer_id):
        self.customer_id = customer_id
        super().__init__(f" Kund ID:{customer_id}, finns redan.")


class CustomerRegister:
   
    """Är ett register som sparar och äger kunder, men det är ingen kund i sig självt.
    Det ärver inget från Customer, utan innehåller kundobjekt i en lista. Detta kallas komposition."""

    def __init__(self):
        self._customers = []  

    def add(self, customer):
        """Lägger till en kund i listan. Den validerar även att kunden tillhör Customer-klassen
        eller dess subklasser (annars TypeError), och att samma kund-id inte läggs till två gånger
        (annars DuplicateCustomerError)."""
        
        if not isinstance(customer, Customer):  
            raise TypeError("Registret tar bara kunder")  

        for existing in self._customers:  
            if existing.customer_id == customer.customer_id:  
                raise DuplicateCustomerError(customer.customer_id)  
        self._customers.append(customer)  

    def list_all(self):
        """Skickar tillbaka en kopia av kundlistan. Den skickar endast tillbaka en kopia,
        så att ingen utanför registret kan ändra registrets egen lista."""
        return list(self._customers)  

    def save_csv(self, path):
        """Gör om varje kundobjekt till en lista och sparar den som en rad i CSV-filen path.
        Filen får en rubrikrad, och första kolumnen (customer_type) hämtas från label().
        Fält som inte gäller kundtypen lämnas tomma.
        Om filen inte kan sparas fångas OSError och ett meddelande skrivs ut."""
        try:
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
        except OSError:
            print(f"Could not save to {path}")

    def load_csv(self, path):
        """Read customers from a CSV file and add them to the register."""
        try:
            with open(path, encoding="utf-8", newline="") as file:  # opens the CSV file for reading
                reader = csv.reader(file)  # creates a csv reader and saves it in the variable "reader"
                header = next(reader)  # saves the header row in the variable "header"

                for row in reader:
                    if not row:
                        continue
                    if row[0] == "privat":
                        customer = PrivateCustomer(row[1], row[2], row[3], row[4],
                                                   float(row[5]),
                                                   row[6] == "True",
                                                   row[7])
                    elif row[0] == "företag":
                        customer = CompanyCustomer(row[1], row[2], row[3], row[4],
                                                   float(row[5]),
                                                   row[8], row[9], row[10])
                    else:
                        raise ValueError(f"Okänd kundtyp: {row[0]}")
                    self.add(customer)
        except FileNotFoundError:
            print(f"The file: {path} could not be found ")
        except ValueError as error:
            print(error)
        except DuplicateCustomerError as error:
            print(error)

    def find_by_name(self, text):
        """Return a list of customers whose name contains text. Empty list if no match."""
        result = []  # skapar en tom lista
        for customer in self._customers:  # loopar igenom kunderna i listan av kunder
            if text in customer.name:  # söker om texten finns i kundens namn
                result.append(customer)  # lägger till hela kunden i result
        return result  # skickar tillbaka listan med träffar (tom om inga träffar)

    def delete_customer(self, customer_id):  # customer_id skickas in som parameter
        # TODO: docstring
        for existing in self._customers:  # loopar igenom kunderna i registret
            if existing.customer_id == customer_id:  # är det här kunden med rätt id?
                self._customers.remove(existing)  # tar bort hela kunden
                print(f"Kund-ID {customer_id} togs bort.")
                return
        print(f"Kund-ID {customer_id} finns inte i registret.")  # nås bara om inget id matchade 