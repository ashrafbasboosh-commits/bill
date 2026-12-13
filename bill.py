# bill & seating helper

# part 1: define a function using positional arguments
def total_bill(bill_amount, tip_perc):
    # calculate final bill after adding tip
    total = bill_amount * (1 + 0.01 * tip_perc)
    total = round(total, 2)
    print(f"please pay ${total}")
    return total


# part 2: call the function with positional arguments
total_bill(150, 20)


# part 3: define a recursive function with a docstring
def seating_arrangements(guests):
    """this is a recursive function to find the number of seating arrangements for guests."""

    # base case
    if guests == 0 or guests == 1:
        return 1

    # recursive case
    else:
        return guests * seating_arrangements(guests - 1)


# part 4: access and print the docstring
print(seating_arrangements.__doc__)


# part 5: display seating arrangement results
print("seating arrangements for 1 guest:", seating_arrangements(1))
print("seating arrangements for 2 guests:", seating_arrangements(2))
print("seating arrangements for 3 guests:", seating_arrangements(3))
print("seating arrangements for 5 guests:", seating_arrangements(5))