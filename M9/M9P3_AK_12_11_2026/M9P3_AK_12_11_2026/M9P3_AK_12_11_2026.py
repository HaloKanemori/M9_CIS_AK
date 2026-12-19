
#M9P3: MPG Program

#Function
def compute_mpg(miles, gallons): #Handles simple mpg calc
    mpg = miles / gallons
    return mpg


#Input
continue_input = input("Enter a trip? Yes or No: ")
count = 0

#Process
while continue_input.lower() == "yes":

    destination_city = input("Enter destination city: ")
    miles = float(input("Enter miles traveled: "))
    gallons = float(input("Enter gallons used: "))

    mpg = compute_mpg(miles, gallons)

    count = count + 1

    #OutputLoop
    print()
    print("Destination City:", destination_city)
    print("Miles Traveled:", f"{miles:.2f}")
    print("Miles Per Gallon:", f"{mpg:.2f}")

    print()
    continue_input = input(
        "Enter another trip? Yes or No: "
    )

#OutputEnd
print()
print("Number of Trips:", count)

