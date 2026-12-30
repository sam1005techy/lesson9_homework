num=int(input("enter a number: "))
temp=num
reverse=0
digit=temp%10
print("the last digit:",digit)

while temp>0:
    digit=temp%10
    reverse=reverse*10+digit
    temp//=10
print("reverse of:",num,"is",reverse)
      