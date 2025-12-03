# #1

# class Kompyuter:
#     def __init__(self, brand, color, price):
#         self.brand=brand
#         self.color=color 
#         self.price=price 

#     def devais(self):
#         return f"Devais brendi {self.brand} uning rangi {self.color} narxi ${self.price}"

# pc=Kompyuter("Predator", "Qora", "7000")
# print(pc.devais())        
 
# class Noutbuk(Kompyuter):
#     def __init__(self, brand, color,price):
#         super().__init__(brand,color,price)
    
#     def devais(self):
#         return f"Devais brendi {self.brand} uning rangi {self.color} narxi ${self.price}"

# nb=Noutbuk("Asus", "white", "1000")
# print(nb.devais())        

# class Planshet(Kompyuter):
#     def __init__(self,brand,color,price):
#         super().__init__(brand,color,price)

#     def devais(self):
#         return f"Devais brendi {self.brand} uning rangi {self.color} narxi ${self.price}" 

# pl=Planshet("Ipad", "Gray", "1200")
# print(pl.devais())  

#2

# class Xodim:
#     def __init__(self, name, age):
#         self.name=name 
#         self.age=age 

#     def ish(self):
#         return f"Xodim ismi {self.name} yoshi {self.age}"

# odam1=Xodim("Gadjimurat", "1000")
# print(odam1.ish())            

# class Menejer(Xodim):
#     def __init__(self, name, age):
#         super().__init__(name, age)

#     def ish(self):
#         return f"Xodim ismi {self.name} yoshi {self.age}"

# obj=Menejer("Magomed", "999")
# print(obj.ish())

#3

class Transport:
    def __init__(self, name, color, type):
        self.name=name 
        self.color=color 
        self.type=type

    def uzb(self):
        return f"Tansport nomi: {self.name}, rangi: {self.color}, turi: {self.type}"

car=Transport("Kema", "oq", "Suvda harak qiladigan")
print(car.uzb())           

class Avtobus(Transport):
    def __init__(self, name, color, type):
        super().__init__(name,color,type)

    def uzb(self):
        return f"Tansport nomi: {self.name}, rangi: {self.color}, turi: {self.type}"

bus=Transport('bmw','pink','moshina')
print(bus.uzb())        

class Samolyot(Transport):
    def __init__(self, name, color, type):
        super().__init__(name,color,type)

    def uzb(self):
        return f"Tansport nomi: {self.name}, rangi: {self.color}, turi: {self.type}"

fly=Transport("Samolyot", "Ko\'k", "Havoda uchadigan")

#4

class UFC:
    def __init__(self, name, boss):
        self.name=name
        self.boss=boss

    def fight(self):
        return f"Promoution name {self.name}, bos name {self.boss}"

kfc=UFC('UFC', "Dana White")
print(kfc.fight())

class EagleFC(UFC):
    def __init__(self, name, boss, record):
        super().__init__(name, boss)
        self.record=record

    def fight(self):
        return f"Promoution name {self.name}, boss name {self.boss}, boss record {self.record}"

efc=UFC("Eagle", "Khabib Narmagomedov", "29-0")
print(efc.fight())        
   


               
