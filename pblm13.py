#static method

class Temperature:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return(celsius * 9/5) + 32
temp = Temperature.celsius_to_fahrenheit(0)
print("Temperature in fahrenheit:" , temp)