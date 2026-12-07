print("Welcome to the number analyzer!")
newnum=True
analysis=0
while newnum==True:
    analysis+=1
    num=int(input("Enter a whole number:"))
    print(f"Number:{num}") 

    if num>0:
        sign="Positive"
    elif num<0:
        sign="Negative"
    else :
        sign="Neutral (0)"

    if num!=0:
        #divisible by 2
        if num%2 == 0:
            div2="Divisible by 2"
            rem2=0
        else:
            div2="Not divisible by 2"
            rem2=num%2


        #divisible by3
        if num%3 == 0:
            div3="Divisible by 3"
            rem3=0
        else:
            div3="Not divisible by 3"
            rem3=num%3
        
        #div 5
        if num%5 == 0:
            div5="Divisible by 5"
            rem5=0
        else:
            div5="Not divisible by 5"
            rem5=num%5

        if div3=="Divisible by 3" and div5=="Divisible by 5":
            div3_5="Divisible by 3 and 5"
        else:
            div3_5="Not divisible by 3 and 5 together"
        
        sq=num**2
        cube=num**3
        double=num*2
        half=num/2
        rem10=num%10
        temp = abs(num)
        digit_sum = 0

        while temp > 0:
            digit = temp % 10
            digit_sum = digit_sum + digit
            temp = temp // 10
        
        print(sign)
        print(f"{div2}\n{div3}\n{div5}")
        print(f"Square:{sq}\nCube:{cube}\nDouble:{double}\nHalf:{half}")
        print(f"Remainder when divided by 2:{rem2}\nRemainder when divided by 3:{rem3}\nRemainder when divided by 5:{rem5}\nRemainder when divided by 10:{rem10}")
        print(f"Sum of digits:{digit_sum}")


    else:
        print("The number is zero.\nThe number is even.\nThe number is divisible by 3.\nThe number is divisible by 5.\nThe number is divisible by both 3 and 5.")
        print("Square: 0\nCube: 0\nDouble: 0\nHalf: 0.0")
        print("Remainder when divided by 2: 0\nRemainder when divided by 3: 0\nRemainder when divided by 5: 0\nRemainder when divided by 10: 0")
        print("Sum of digits : 0")

    addnum=input("Analyze a new number(y/n)?")
    if (addnum[0].capitalize())=="Y":
        newnum=True
    else :
        newnum=False
        print(f"End of number analysis.\nNumber of analysis done: {analysis}")
    
