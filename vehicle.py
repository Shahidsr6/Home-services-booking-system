class vehicle:
    def __init__(self, brand,color):
        self.color = color
        self.brand = brand

        #for check weather cat it be access by chiled class
        self.f = 10


        

car1 = vehicle("honda","red")


class bike(vehicle):
    def __init__(self,brand , color):
        super().__init__( brand,color)

    def bike_specification(self):
        print(f"Bike brand  is {self.brand} and color is {self.color}")


class car(vehicle):
    def __init__(self, brand , color):
        super().__init__(brand,color)

    def car_specification(self):
        print(f"Car brand is {self.brand} and color is {self.color}")

        #yes it wokrs
        print(self.f)

bk = bike("honda","red")
car1 =car("toyota", "black")

bk.bike_specification()
car1.car_specification() 








    
