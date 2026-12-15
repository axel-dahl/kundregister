from customer import Customer, PrivateCustomer, CompanyCustomer

sofia = PrivateCustomer("C87593", "Sofia Martinez", "martinez@mail.example",
                        "Värnamo", 2.0, False, "19850101")

print(sofia.label())    # vad ger label för en privatkund?
print(sofia)            # hur ser __str__ ut?
print(sofia.city)       # ärvt attribut från Customer
print(sofia.is_pep)     # eget attribut i PrivateCustomer