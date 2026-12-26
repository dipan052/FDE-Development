class Car:
    def __init__(self,brand,model,year):
        self.brand=brand
        self.model=model
        self.year=year

    def display(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Year: {self.year}")

bmw=Car("BMW","M5","2019")
mercedes=Car("Mercedes-Benz","Maybach","2020")
bmw.display()

