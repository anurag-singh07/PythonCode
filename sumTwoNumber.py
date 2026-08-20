a=2
b=5
sum=a+b
print(sum)
#EXPRESSION EXECUTION

#String and Numeric value can operate together with *
Text="@"
print(2*Text*3)

#String and string can operate with + i.e known as cancatenation
A,B="2",3
Text="@"
print((A+Text)*B)
#Numeric value can operate with all arithmatic operators
A,B=2,3
C=4
print(A+B*C)
#Arithmatic expression with Integer and float will result in float
A,B=10,5.0
C=A*B 
print(C)
#Result of division operator with two integer will be float
A,B=1,2
C=A/B 
print(C)
#FLOUR  values gives closest integer ,which is lesser than or equal to the float value
#Result of(A//B) is same as floor (A/B)
A,B=12,5
C=A//B
print(C)

A,B=-12,5
C=A//B 
print(C) 
#output is -3 because -3 is smallest value

#Remainder is negative when denominator is neagtive
A,B=-5,2
C=A%B 
print(C)

A,B=5,2
C=A%B 
print(C)

A,B=5,-2
C=A%B 
print(C) 



