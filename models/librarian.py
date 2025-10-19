from models.member import Member

class Librarian(Member): # inheritance

    # overriding the parent function
    def display_role(self):
        print('This refers to the Librarian')
        # overriding is an example of 'Polymorphism'



