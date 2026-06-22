# class method
class College:
    College_name = "ABC college"
    @classmethod
    def change_name(cls , new_name):
        cls.College_name = new_name
c1 = College()
print("College name before change:", c1.College_name)
College.change_name("xyz college")
print("college name after change:" , c1.College_name)
