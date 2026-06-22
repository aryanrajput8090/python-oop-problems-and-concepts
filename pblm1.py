#Slightly Better
class mobile:
    def __init__(self, name , price):
        self.name = name 
        self.price = price
#creating object
mobile1 = mobile("iphone" , 1000)
mobile2 = mobile("samsung" , 800)
mobile3 = mobile("oneplus" , 600)
#accessing object attributes
print(mobile1.name, mobile2.price, mobile3.name)