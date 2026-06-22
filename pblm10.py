"""Create class Counter:

class variable: count = 0
every time object is created → increase count

"""
class Counter:
    count = 0

    def __init__(self):
        Counter.count +=1
#creating objects
c1 = Counter()
c2 = Counter()
c3 = Counter()
print("Total object created:", Counter.count)
