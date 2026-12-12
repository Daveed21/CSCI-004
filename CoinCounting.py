

#Gathering user input for total amount and whether they want the most or least change
TotalCents = int(input("Enter the total amount of the item in cents: "))
AmountGiven = int(input("How much would you like to give the cashier in cents?"))
MostOrLeastChange = input("Would you like the most or least change? (Enter '1' for most or '2' for least): ")

#Didnt end up needing this just a oops in the brain 
# TotalCents = int(inputTotal)



#Dedicating variables to each denomination of currency
Fifty = 0
Twenties = 0
Tens = 0
Fives = 0
Twos = 0
Ones = 0
FiftyCents = 0
Quarters = 0
Dimes = 0
Nickels = 0
Pennies = 0

#Almost forgot to include if the amount given by the customer didn't exceed the amount of the item to ask for more money
if(TotalCents > AmountGiven):

    # Starting if statement to determine whether the user wants the most or least change 
    if MostOrLeastChange == '2':

        #When TotalCents is greater than amount ___ add counter to the number of times that denomination can be used and subtract that amount 
        #from TotalCents until TotalCents is less than that denomination. Repeat for each denomination of currency.

        while TotalCents >= 5000:
            TotalCents = TotalCents - 5000
            Fifty = Fifty + 1

        while TotalCents >= 2000:
            TotalCents = TotalCents - 2000
            Twenties = Twenties + 1

        while TotalCents >= 1000:
            TotalCents = TotalCents - 1000
            Tens = Tens + 1

        while TotalCents >= 500:
            TotalCents = TotalCents - 500
            Fives = Fives + 1

        while TotalCents >= 200:
            TotalCents = TotalCents - 200
            Twos = Twos + 1

        while TotalCents >= 100:
            TotalCents = TotalCents - 100
            Ones = Ones + 1

        while TotalCents >= 50:
            TotalCents = TotalCents - 50
            FiftyCents = FiftyCents + 1

        while TotalCents >= 25:
            TotalCents = TotalCents - 25
            Quarters = Quarters + 1

        while TotalCents >= 10:
            TotalCents = TotalCents - 10
            Dimes = Dimes + 1

        while TotalCents >= 5:
            TotalCents = TotalCents - 5
            Nickels = Nickels + 1

        while TotalCents >= 1:
            TotalCents = TotalCents - 1
            Pennies = Pennies + 1


    #If user wants the most change... just take pennies lol
    elif MostOrLeastChange == '1':

        while TotalCents >= 1:
            TotalCents = TotalCents - 1
            Pennies = Pennies + 1


    #Invalid user input since it wasnt one of the two options given
    else:
        print("Invalid input. Please enter '1' for most change or '2' for least change.")


    #Print the number of each denomination of currency that will be given as change
    print("You are given", Fifty, "Fifty dollar bill(s),", Twenties, "Twenty dollar bill(s),", Tens, "Ten dollar bill(s),", 
        Fives, "Five dollar bill(s),", Twos, "Two dollar bill(s),", Ones, "One dollar bill(s),", FiftyCents, 
        "Fifty cent(s),", Quarters, "Quarter(s),", Dimes, "Dime(s),", Nickels, "Nickel(s) and", Pennies, "Penny(ies).")

else:
    print("Nope sorry sir, you need more cash")
