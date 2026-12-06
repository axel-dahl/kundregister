class Customer:
    def __init__(self, customer_id, name, email, city, risk_rating):
        self.customer_id=customer_id
        self.name=name
        self.email=email
        self.city=city
        self.risk_rating=risk_rating

    def label(self):
        return "Kund"
    
    def __str__(self):
        return f"{self.name} har riskrating {self.risk_rating}"

class PrivateCustomer(Customer):
    def __init__(self, customer_id, name, email, city, risk_rating, is_pep, personal_id ):
        super().__init__(customer_id, name, email, city, risk_rating)
        self.is_pep=is_pep
        self.personal_id=personal_id

    def label(self):
        return "Privatkund"

class CompanyCustomer(Customer):
    def __init__(self, customer_id, name, email, city, risk_rating, sni_code, incorporation_date, org_number):
        super().__init__(customer_id, name, email, city, risk_rating)
        self.sni_code=sni_code 
        self.incorporation_date=incorporation_date
        self.org_number=org_number

    def label(self):
        return "Företagskund"

class CustomerRegister:
    def __init__(self):
        self._customers =[]

    def add(self, customer):
        if not isinstance(customer, Customer):
            raise TypeError("Registret tar bara kunder")
        self._customers.append(customer)

    def list_all(self):
        return list(self._customers)


register=CustomerRegister()
register.add(PrivateCustomer("C87593", "Sofia Martinez", "martinez@mail.exemple", "Värnamo", 2.0, False, "19850101"))
register.add(PrivateCustomer("C58834", "Liam Oconnor", "liamoconnor@mail.exemple", "Umeå", 5.0, True, "19750101"))
register.add(CompanyCustomer("C86989", "Crypto Coin AB", "compliance@cryptocoin.example", "Göteborg", 7.5, "64990", "2025-09-25", "559412-3387"))
register.add(CompanyCustomer("C39290", "Norrsken Data AB", "ekonomi@norrskendata.exemple", "Malmö", 2.5, "62010", "2004-02-22", "556734-2190"))


for customer in register.list_all():
    print(customer.label(), customer)


