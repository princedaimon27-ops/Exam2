#using a while loop the code run the passwords until 
# you enter the correct one ,it stops using break and print correct
def correct_password():
    correct_password="Brainybots"
    while True:
        password= input("Enter the password:")
        if password==correct_password:
            print("correct")
            break
        else:
            print ("repeat")
correct_password()            


