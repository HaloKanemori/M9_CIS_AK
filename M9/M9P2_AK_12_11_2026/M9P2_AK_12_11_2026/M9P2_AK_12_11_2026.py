
#M9P2: Player Battle Avg

#Function
def compute_average(hits, at_bats):  #Works like C++
    batting_average = hits / at_bats
    return batting_average


#Input
continue_input = input("Enter a player? Yes or No: ")
count = 0 #Global count

#Process
while continue_input.lower() == "yes":

    last_name = input("Enter player's last name: ")
    hits = int(input("Enter number of hits: "))
    at_bats = int(input("Enter number of at bats: "))

    batting_average = compute_average(hits, at_bats)

    count = count + 1

    #OutputLoop
    print()
    print("Last Name:", last_name)
    print("Batting Average:", f"{batting_average:.3f}")

    print()
    continue_input = input(
        "Enter another player? Yes or No: "
    )

#OutputEnd
print()
print("Number of Players:", count)

# "Enter another ___? Yes or No: