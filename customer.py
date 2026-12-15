"""Filen innehåller en basklass med metoder för validering av kund-id, e-postadress och namn.
Filen innehåller även två subklasser som har egna attribut, men som också ärver attribut och metoder från basklassen.
"""


class Customer:
    """Customer är basklassen som innehåller de attribut som är gemensamma för alla kunder,
    dvs. kund-id, namn, e-postadress, stad och riskrating. Här sker också valideringen av
    kund-id, namn och e-postadress."""

    def __init__(self, customer_id, name, email, city, risk_rating):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.city = city
        self.risk_rating = risk_rating

    def label(self):
        # Skrivs över i subklasserna som returnerar kundtypen, "privat" eller "företag"
        # Används i __str__ och save_csv för att visa och spara kundtypen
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
        # Kund-id ska ha ett enhetligt format: C följt av siffror, högst 8 tecken.
        # Ett ogiltigt id kastar ValueError, så att kunden aldrig skapas med fel id.
        if not value.startswith("C") or len(value) > 8:
            raise ValueError("Kund-id måste börja på C och får inte vara längre än 8 karaktärer.")
        self._customer_id = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        # E-post ska ha ett enhetligt format: exakt ett "@" med text både före och efter.
        # En ogiltig e-postadress kastar ValueError, så att kunden aldrig skapas med fel e-post.
        parts = value.split("@")
        if len(parts) != 2 or parts[0] == "" or parts[1] == "":
            raise ValueError("E-post måste ha @ med text före och efter.")
        self._email = value

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        # Namn ska ha ett enhetligt format: minst ett tecken som inte är ett mellanslag.
        # strip() tar bort mellanslag före och efter, så att "   " räknas som tomt
        # och namnet sparas utan onödiga mellanslag.
        # Ett ogiltigt namn kastar ValueError, så att kunden inte skapas med fel namn.
        if value.strip() == "":
            raise ValueError("Namn får inte vara tomt.")
        self._name = value.strip()


class PrivateCustomer(Customer):
    """En privatkund. Ärver attribut och metoder från basklassen Customer,
    och har två egna attribut: is_pep (om kunden är en PEP) och personal_id (personnummer)."""

    def __init__(self, customer_id, name, email, city, risk_rating, is_pep, personal_id):
         # super() kör basklassens __init__, som sätter och validerar de gemensamma attributen
        super().__init__(customer_id, name, email, city, risk_rating) 
         # därefter sätts privatkundens egna attribut
        self.is_pep = is_pep
        self.personal_id = personal_id

    def label(self):
        return "privat"


class CompanyCustomer(Customer):
    """ En företagskund. Ärver attribut och metoder från basklassen Customer,
    och har tre egna attribut: sni_code (verksamhetskod), incorporation_date (datum då företaget grundades)
    och org_number (organisationsnummer) """

    def __init__(self, customer_id, name, email, city, risk_rating, sni_code, incorporation_date, org_number):
        # super() kör basklassens __init__, som sätter och validerar de gemensamma attributen
        super().__init__(customer_id, name, email, city, risk_rating)
        # därefter sätts privatkundens egna attribut
        self.sni_code = sni_code
        self.incorporation_date = incorporation_date
        self.org_number = org_number
        
    def label(self):
        return "företag"






