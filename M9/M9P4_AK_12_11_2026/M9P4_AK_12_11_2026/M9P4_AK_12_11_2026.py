
#M9P4: Employee Gross Pay AGAIN

#Function
def compute_rate(job_code): #Handles Pay rate selection
    if job_code == "L":
        rate_of_pay = 25.00
    elif job_code == "A":
        rate_of_pay = 30.00
    elif job_code == "J":
        rate_of_pay = 50.00
    else:
        rate_of_pay = 0.00

    return rate_of_pay


#Input
continue_input = input("Enter an employee? Yes or No: ")
total_gross_pay = 0.00

#Process
while continue_input.lower() == "yes":

    last_name = input("Enter employee last name: ")
    job_code = input("Enter job code (L, A, or J): ").upper()
    hours_worked = float(input("Enter hours worked: "))

    rate_of_pay = compute_rate(job_code)

    if hours_worked > 40:
        overtime_hours = hours_worked - 40
        regular_pay = 40 * rate_of_pay
        overtime_pay = overtime_hours * rate_of_pay * 1.5
        gross_pay = regular_pay + overtime_pay
    else:
        gross_pay = hours_worked * rate_of_pay

    total_gross_pay = total_gross_pay + gross_pay

    #OutputLoop
    print()
    print("Last Name:", last_name)
    print("Gross Pay:", f"${gross_pay:.2f}")

    print()
    continue_input = input(
        "Enter another employee? Yes or No: "
    )

#OutputEnd
print()
print("Total Gross Pay:", f"${total_gross_pay:.2f}")
