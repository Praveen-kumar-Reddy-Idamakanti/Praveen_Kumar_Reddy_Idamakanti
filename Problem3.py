"""
   1) input a = 1, then output : 1
    2) input a = 2, then output : 1, 3
    3) input a = 3, then output : 1, 3, 5
    4) input a = 4, then output : 1, 3, 5, 7
    .
    .
    5) input a = x, then output : 1, 3, 5, 7, ....
"""

#odd number should be printed with the len of a
def printOdd(a):
    a=a-1 if a%2==0 else a #just addded this line for problem 2
    if a==0:
        print("you are given zero!!!!!")
    odd=1
    while a>0: 
        print(odd)
        odd+=2
        a-=1
printOdd(6)