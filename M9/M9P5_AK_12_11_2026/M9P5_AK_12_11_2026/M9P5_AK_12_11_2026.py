
#M9P5: Tuition Again =(


#Function
def compute_tuition(credit_hours, district_code): #Handles district code rates
    if district_code == "I":
        cost_per_credit = 250.00
    else:
        cost_per_credit = 550.00

    tuition = credit_hours * cost_per_credit
    return tuition


#Input
continue_input = input("Enter a student? Yes or No: ")
total_tuition = 0.00

#Process
while continue_input.lower() == "yes":

    last_name = input("Enter student last name: ")
    credit_hours = int(input("Enter credit hours: "))
    district_code = input("Enter district code (I or O): ").upper()

    tuition = compute_tuition(credit_hours, district_code)

    total_tuition = total_tuition + tuition

    #OutputLoop
    print()
    print("Student Last Name:", last_name)
    print("Tuition Owed:", f"${tuition:.2f}")

    print()
    continue_input = input(
        "Enter another student? Yes or No: "
    )

#OutputEnd
print()
print("Total Tuition:", f"${total_tuition:.2f}")
