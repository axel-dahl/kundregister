class Customer:
     def __init__(self, customer_id, name, email, city):
         self.customer_id=customer_id
         self.name=name
         self.email=email
         self.city=city


     def describe(self):
         return f"{self.customer_id}: {self.name}: {self.email}: {self.city}"

    
     def __str__(self):
         return self.describe()

     def __repr__(self):
         return f"Customer({self.customer_id!r}, {self.name!r}, {self.email!r}, {self.city!r})"

lucas=Customer("C30578", "Lucas Anderson", "lucas@mail.com", "Göteborg")
sofia=Customer("C87593", "Sofia Martinez", "martinez@mail.io", "Värnamo")
liam=Customer("C58834", "Liam Oconnor", "liamoconnor@mail.io", "Umeå")
aisha=Customer("C98917", "Aisha Rahmnan", "rahman@mail.com", "Linköping")
mateo=Customer("C55513", "Mateo Rossi", "mateorossi@example.org", "Lund")

customers=[lucas, sofia, liam, aisha, mateo]

for customer in customers:
    print(customer)


