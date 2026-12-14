# TODO: docstring för modulen (vad filen innehåller)


class Customer:
    # TODO: docstring

    def __init__(self, customer_id, name, email, city, risk_rating):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.city = city
        self.risk_rating = risk_rating

    def label(self):
        return "Kund"

    def __str__(self):
        return f"{self.label()}: {self.name} ({self.city}), riskrating {self.risk_rating}"

    def __repr__(self):
        return f"{type(self).__name__}({self.customer_id!r}, {self.name!r})"

    @property
    def customer_id(self):
        return self._customer_id

    @customer_id.setter
    def customer_id(self, value):
        if not value.startswith("C") or len(value) > 8:
            raise ValueError("Kund-id måste börja på C och får inte vara längre än 8 karaktärer.")
        self._customer_id = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        parts = value.split("@")
        if len(parts) != 2 or parts[0] == "" or parts[1] == "":
            raise ValueError("E-post måste ha @ med text före och efter.")
        self._email = value

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if value.strip() == "":
            raise ValueError("Namn får inte vara tomt.")
        self._name = value.strip()


class PrivateCustomer(Customer):
    # TODO: docstring

    def __init__(self, customer_id, name, email, city, risk_rating, is_pep, personal_id):
        super().__init__(customer_id, name, email, city, risk_rating)
        self.is_pep = is_pep
        self.personal_id = personal_id

    def label(self):
        return "privat"


class CompanyCustomer(Customer):
    # TODO: docstring

    def __init__(self, customer_id, name, email, city, risk_rating, sni_code, incorporation_date, org_number):
        super().__init__(customer_id, name, email, city, risk_rating)
        self.sni_code = sni_code
        self.incorporation_date = incorporation_date
        self.org_number = org_number

    def label(self):
        return "företag"






