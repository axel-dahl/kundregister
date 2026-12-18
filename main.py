"""Menyprogrammet för kundregistret.

I början av modulen skapas variabeln register, som blir ett nytt, tomt CustomerRegister.
Sedan läses alla kundobjekt in till registret från CSV-filen. Med hjälp av en meny kan
användaren ändra registret, t.ex. lägga till eller ta bort kunder. Användaren kan också
söka på namn, lista alla kunder som finns i registret, spara och läsa in registret
till/från CSV-filen, och avsluta menyn.
"""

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
        # I valet att lägga till en kund ligger koden i try/except, så att fel kan fångas
        # utan att krascha programmet. Detta ifall användaren försöker lägga till en kund som
        # inte klarar valideringen, skriver text i riskrating, eller försöker lägga till en kund som redan finns.
        # Då kastar setter-metoderna eller float ett ValueError, eller add ett DuplicateCustomerError,
        # och felet fångas här så att ett felmeddelande skrivs ut.
        
        try:
            customer_type = input("Typ (privat/företag): ")
            customer_id = input("Kund-ID: ").upper()
            name = input("Namn: ")
            email = input("E-post: ")
            city = input("Stad: ")
            risk_text = input("Riskrating: ")          

            if "" in [customer_type, customer_id, name, email, city, risk_text]:
             raise ValueError("Inget fält får vara tomt.")

            risk_rating = float(risk_text)

            if customer_type == "privat":
                 # Om användaren skriver "ja" i input så blir is_pep True. Annars blir den False
                # och kunden klassas inte som PEP.
                is_pep = input("PEP (ja/nej): ").lower() == "ja"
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
        except IndexError:                                
            print("En rad i filen saknar kolumner.")    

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
        

    elif choice == "6":
        # Ett nytt, tomt kundregister sparas i variabeln "register", dit kundlistan i CSV-filen laddas in som kundobjekt.
        # Detta så att inte samma kunder läggs till två gånger, vilket
        # orsakar dubbletter och kastar DuplicateCustomerError.
        register = CustomerRegister()
        register.load_csv("kunder.csv")
        

    elif choice == "0":
        print("Adjö, Välkommen åter!")
        break

    else:
        print("Valet finns inte.")
   