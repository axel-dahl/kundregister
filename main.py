# TODO: docstring för modulen (vad filen gör)

from customer import PrivateCustomer, CompanyCustomer
from register import CustomerRegister, DuplicateCustomerError

register = CustomerRegister()
register.load_csv("kunder.csv")  # läser in kunderna från filen vid start

while True:
    print()
    print("1. Lägg till kund")
    print("2. Ta bort kund")
    print("3. Sök på namn")
    print("4. Lista alla")
    print("5. Spara till fil")
    print("6. Läs in från fil")
    print("0. Avsluta")

    choice = input("Välj: ")

    if choice == "1":
        try:
            customer_type = input("Typ (privat/företag): ")
            customer_id = input("Kund-ID: ")
            name = input("Namn: ")
            email = input("E-post: ")
            city = input("Stad: ")
            risk_rating = float(input("Riskrating: "))

            if customer_type == "privat":
                is_pep = input("PEP (ja/nej): ") == "ja"
                personal_id = input("Personnummer: ")
                customer = PrivateCustomer(customer_id, name, email, city,
                                           risk_rating, is_pep, personal_id)
            elif customer_type == "företag":
                sni_code = input("SNI-kod: ")
                incorporation_date = input("Registreringsdatum: ")
                org_number = input("Organisationsnummer: ")
                customer = CompanyCustomer(customer_id, name, email, city,
                                           risk_rating, sni_code, incorporation_date, org_number)
            else:
                raise ValueError("Typen måste vara privat eller företag.")

            register.add(customer)
            print(f"{name} lades till.")
        except ValueError as error:
            print(f"Kunde inte lägga till kunden: {error}")
        except DuplicateCustomerError as error:
            print(f"Kunde inte lägga till kunden: {error}")

    elif choice == "2":
        customer_id = input("Kund-ID att ta bort: ")
        register.delete_customer(customer_id)

    elif choice == "3":
        text = input("Sök på namn: ")
        result = register.find_by_name(text)
        if result == []:
            print("Inga träffar.")
        else:
            for customer in result:
                print(customer)

    elif choice == "4":
        for customer in register.list_all():
            print(customer)

    elif choice == "5":
        register.save_csv("kunder.csv")
        print("Registret sparades till kunder.csv.")

    elif choice == "6":
        register = CustomerRegister()
        register.load_csv("kunder.csv")
        print("Registret lästes in från kunder.csv.")

    elif choice == "0":
        print("Hej då!")
        break

    else:
        print("Valet finns inte.")
   