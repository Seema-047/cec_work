#count the number of digit in a  given number
def count_digits(n):
    return len(str(abs(n)))



number = int(input("Enter a number: "))
digit_count = count_digits(number)
print("The number of digits in", number, "is:", digit_count)
