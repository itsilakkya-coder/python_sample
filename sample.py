#Polindrome
A="APPA"
B=A[::-1]
if A==B:
    print("It is polindrome")
else:
    print("It is not polindrome")
    
    
#Multiplication table using two for loops
#For loop
i=3
for x in range(1,11,1):
    print(i,'X',x,'=',i*x)
    
    
#while loop
i=1
while(i<11):
    print('2','x',i,'=',i*2)
    i+=1
else:
    print("The loop is over")
    
    
    
#Printing *
for x in range(1,6,1):
    for y in range(1,6,1):
        print('*'*y)