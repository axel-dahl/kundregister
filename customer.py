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







