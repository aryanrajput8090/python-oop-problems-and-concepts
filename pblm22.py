class UserAccount:
    def __init__(self , username , password):
        self.username = username
        self.__password = password  #private variable

    def set_password(self , new_password): #only allow if length >=6

        if len(new_password) >= 6:
            self.__password = new_password
            print("Password updated successfully")
        
        else:
            print("Password must be at least 6 characters long")
    def check_password(self , password):
        return password == self.__password
    
u1 = UserAccount("aryan" , "pass123")
print(u1.check_password("pass123"))
u1.set_password("newpass")
print(u1.check_password("newpass"))