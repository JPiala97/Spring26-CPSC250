# Write your funky method here
def funky_factor(n):
    if n < 0:
        return None
    elif n % 2 != 0:
        return n * 100
    else:
        factor = 1
        for i in range(1, n + 1):
            factor *= i
        return factor

# Note: You will have a 0 for HW grade until this is defined!



# Do not put while loop or input() above here!
if __name__ == '__main__':
    while True:
        num = (int(input("Enter a number: ")))
        ans = funky_factor(num)
        if ans is None:
            print("Must not be negative")
            break
        else:
            print(f'funky_factor({num}) = {ans}')

    # Write your input loop and call funky here

