from models.member import Member

# student class is a child class of Member class
class Student(Member): #child (parent)

    def __init__(self,name, user_id, phone_num):
        super().__init__(name, user_id)
        self.phone_number = phone_num

    # overriding the parent function
    def display_role(self):
        print('This refers to a student')
        # overriding is an example of 'Polymorphism'

    def dummyFunction(self):
        print("there's nothing here")