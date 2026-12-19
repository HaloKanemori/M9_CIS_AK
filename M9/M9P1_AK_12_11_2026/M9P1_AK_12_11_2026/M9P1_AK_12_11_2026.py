
#M9P1: QPD or Quantity, Price, & Discount =)


#Function
def compute_total(qty, unit_price): # I love functions, simple but complex and needed for some input checkers in C++
    extended_price = qty * unit_price

    if extended_price > 10000:
        extended_price = extended_price * 0.90

    return extended_price  #This function handles overall calculations


#Input
continue_input = input("Enter an item? Yes or No: ")
total_ext_price = 0.00

#Process
while continue_input.lower() == "yes":

    qty = int(input("Enter quantity: "))
    unit_price = float(input("Enter unit price: "))

    extended_price = compute_total(qty, unit_price)

    total_ext_price = total_ext_price + extended_price

    #OutputLoop
    print()
    print("Quantity:", qty)
    print("Unit Price:", f"${unit_price:.2f}")
    print("Extended Price:", f"${extended_price:.2f}")

    print()
    continue_input = input(
        "Enter another item? Yes or No: "
    )

#OutputEnd
print()
print("Total Extended Price:", f"${total_ext_price:.2f}")

