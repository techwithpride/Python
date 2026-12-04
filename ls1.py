from unittest import case


n=int(input("Enter a number 1: "))
m=int(input("Enter a number 2: "))

a= n + m
b= n - m
c= n * m
d= n / m
e= n % m

x=input("Enter the operation you want to perform (+, -, *, /, %): ")
match x:
  case "+":
      print("The sum of the two numbers is: ", a)
  case "-":
      print("The difference of the two numbers is: ", b)
  case "*":
      print("The product of the two numbers is: ", c)
  case "/":
    print("The division of the two numbers is: ", d)
  case "%":
     print("The remainder of the two numbers is: ", e)
  case _:
    print("Invalid operation")