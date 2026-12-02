"""Operations on numbers"""

def numbers(m,n):
    for i in range(m,m+n):
        print(i*2-1+7)

m=int(input("Enter the starting number: "))
n=int(input("Enter the number of terms: "))

numbers(m,n)