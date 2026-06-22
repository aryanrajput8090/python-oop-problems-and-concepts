class book:
    def __init__(self , title , author):
        self.title = title
        self.author = author
#creating object
book1 = book("To kill a mockingbird" , "Harper Lee")
book2 = book("1984 " ," George Orwell")
#accessing object attributes
print(book1.title, book2.author)