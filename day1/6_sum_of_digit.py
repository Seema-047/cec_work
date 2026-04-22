#write a python program to find the sum of digits of a number
num=int(input("enter a number:"))
sum_of_digit=0
while num > 0:
    digit =num%10
    sum_of_digit += digit
    num=num
print("sum of digit is:",sum_of_digit)


