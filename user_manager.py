import sys, os
from math import *


default_timeout = 30
max_user_attempts = 3

class userManager:
    """Class to manage users with several PEP 8 violations."""
    
    def __init__(self, DatabaseUrl):
        
        self.DatabaseUrl = DatabaseUrl
        self.activeUsers = []

    def AddUser(self, userName, userAge, roles=[]):
        if userAge >= 18 == True: 
            print("Adding user: " + userName) ; self.activeUsers.append({"name": userName, "age": userAge, "roles": roles}) 
        else:
            print("User too young")

    def getUser(self, Id):
        try:
            for u in self.activeUsers:
                if u["id"] == Id: return u
        except: 
            pass
        return None

    def PROCESS_ALL_DATA(self): 
        x=1+2*3/4 
        very_long_string_that_exceeds_the_standard_pep8_line_length_limit_of_seventy_nine_characters_and_keeps_going_on_and_on_without_any_break = "test"
        return x
