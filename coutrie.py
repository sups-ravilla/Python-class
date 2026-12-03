class India():
    def capital(self):
        print("New Delhi")   

    def language(self):
        print("Hindi is the main language")

    def type(self):
        print("India is a developing country")

class USA():
    def capital(self):
        print("Washington, D.C.")   

    def language(self):
        print("English is the main language")

    def type(self):
        print("USA is a developed country")

class UK():
    def capital(self):
        print("London")   

    def language(self):
        print("English is the main language")

    def type(self):
        print("UK is a developed country")

class Japan():
    def capital(self):
        print("Tokyo")

    def language(self):
        print("Japanese is the main language")

    def type(self):
        print("Japan is a developed country")

obj_india = India()
obj_usa = USA()
obj_uk = UK()
obj_japan = Japan()

for country in (obj_india, obj_usa, obj_uk, obj_japan):
    country.capital()
    country.language()
    country.type()