a_username="EMC"
a_password="Emma watson"

uname=input("Enter name : ")
password=input("Enter Password : ")



def validate():
    if (a_username==uname and a_password==password):
        print("Correct")
    else:
        print("Incorrect")


validate()
