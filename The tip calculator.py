#1 A Calculator which asks for the total bill amount and number of people.

def Calculator():
    print("the tip calculator")
    percent =0.15
    total_bill = float(input("Enter your total bill here:"))
    people = int(input("Enter the number of people :"))
    tip = total_bill * percent
    mult =total_bill + people
    owes = mult/ people
    print(f"Each person tip owing is {owes}")
Calculator()    

