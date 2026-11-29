#conditional statements

age = 18
if age >= 18 :
    print("you are eligible to vote") #indentation 

age = 16
if age >= 18 :
    print("you are eligible to vote")
elif age < 18 :
    print("you are not eligible to vote")

light = "yellow"
if light == "red" :
    print("stop")
elif light == "green" :
    print("go")
elif light == "yellow" :
    print ("wait")

num = 10
if num > 4 :
    print("num is greater  than 4")
if num > 9 :
    print("num is greater than 9")

num = 3
if num > 7 :
    print("num is greater than 7")
else :
    print("num is not greater than 7")

marks = 72
if marks >= 90 :
    print("grade A")
elif marks >= 80 and marks < 90 :
    print("grade B")
elif marks >= 70 and marks < 80 :
    print("grade C")
elif marks < 70 :
    print("grade D")

# nesting

age = 34
if age >= 18 :
    print("you are eligible to vote")
    if age >= 80 :
        print("you are senior citizen")
    else :
        print("you are not senior citizen")
else :
    print("you are not eligible to vote")

# practice 1

num = 11
if num % 2 == 0 :
    print ("Even")
else :
    print("Odd")

# practice 2

num = 49 
if num % 7 == 0 :
    print ("divisible by 7")
else :
    print("not divisible by 7")

# practice 3
a = int(input("Enter first number : "))
b = int(input("Enter second number : "))
c = int(input("Enter third number : "))

if a > b and a > c :
    print("a is greater")
elif b > a and b > c :
    print("b is greater")   
else :
    print("c is greater")
