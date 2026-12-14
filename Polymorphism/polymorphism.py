class India:
    def type(self):
        print("India is a developing country.")
    def capital(self):
        print("Delhi is the capital of India.")
    def language(self):
        print("Hindi is the most spoken language in India")
class USA:
    def type(self):
        print("USA is a developing country.")
    def capital(self):
        print("Washington D.C. is the capital of USA.")
    def language(self):
        print("English is the language of USA.")
class Canada:
    def type(self):
        print("Canada is a developing country.")
    def capital(self):
        print("Ottawa is the capital of Canada.")
    def language(self):
        print("English is the language of Canada.")
ob1 = India()
ob2 = USA()
ob3 = Canada()
for country in (ob1, ob2, ob3):
    country.capital()
    country.language()
    country.type()
