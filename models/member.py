from abc import ABC,abstractclassmethod

class Member(ABC):
    # constructor with name and userId
    def __init__(self,name, user_id):
        self.name = name
        self.user_id = user_id

    @abstractclassmethod
    def display_role(self):
        pass
         # this is a placeholder
        # it does not contribute anything to
        # the function


    def normal_Function (self):
        pass