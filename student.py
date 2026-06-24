#create a class 
class Restaurant:
    def __init__(self, name, cuisine_type):
        self.name = name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(self.name)
        print(self.cuisine_type)

    def open_restaurant(self):
        print(f'{self.name} restaurant is open for business')

restaurant1 = Restaurant("Mediterrano", "Italian_Food")

restaurant1.describe_restaurant()
restaurant1.open_restaurant()
