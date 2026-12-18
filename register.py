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
            print(f"Registret sparades till {path}.")    
        except OSError:
            print(f"Could not save to {path}")

    def load_csv(self, path):
            
        """Läser CSV-filen och gör om varje rad av kunder till ett nytt kundobjekt. Kolumnen customer_type i CSV-filen
        avgör om det nya kundobjektet skapas som privatkund eller företagskund. Det nya kundobjektet går igenom valideringsprocessen
        igen, som när en ny kund skapas. Om filen saknas, eller om en rad är ogiltig (t.ex. okänd kundtyp, ogiltig e-post
        eller dubblett), fångas felet och ett meddelande skrivs ut."""
        try:
            with open(path, encoding="utf-8", newline="") as file:  
                reader = csv.reader(file)  
                header = next(reader)  

                for row in reader:
                    if not row:
                        continue
                     # Allt i en CSV-fil är text: risk görs om till ett tal, och is_pep blir True bara om texten är "True"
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
            print(f"Registret lästes in från {path}.") 
        except FileNotFoundError:
            print(f"The file: {path} could not be found ")
        except ValueError as error:
            print(error)
        except DuplicateCustomerError as error:
            print(error)
        except IndexError:
             print("En rad i filen saknar kolumner.")

    def find_by_name(self, text):
        """Söker efter kunder på namn. Loopar igenom registrets lista och returnerar en ny lista
        med alla kunder vars namn innehåller söktexten, så det räcker med en del av namnet.
        Hittas ingen matchning returneras en tom lista."""
        result = []
        search_text = text.lower()             # söktexten med små bokstäver

        for customer in self._customers:
            customer_name = customer.name.lower()  # kundens namn med små bokstäver
            if search_text in customer_name:
                result.append(customer)

        return result
         

    def delete_customer(self, customer_id):
        """Tar bort kunden med det angivna kund-id:t. Kundlistan loopas igenom, och om kund-id:t
        finns tas hela kunden bort och ett meddelande som bekräftar borttagningen skrivs ut.
        Om kund-id:t inte finns i listan skrivs ett meddelande ut om att kunden inte finns i registret."""
        for existing in self._customers:  
            if existing.customer_id == customer_id:  
                self._customers.remove(existing) 
                print(f"Kund-ID {customer_id} togs bort.")
                return # avslutar metoden, så att "finns inte"-meddelandet inte skrivs ut
        print(f"Kund-ID {customer_id} finns inte i registret.")  