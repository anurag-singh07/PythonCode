#Print the number from 1 to 100
"""i=1
while i<= 100:
    print(i)
    i+=1"""


#reverse number
"""i=100
while i>=1:
    print(i)
    i -=1"""

#Print the multiplication table of a number n.
"""n=int(input("Enter the number: "))
i=1
while i<=10:
    print(7*i)
    i+=1"""

#Print the element of the following list using loop:
#[1,4,9,16,25,36,49,64,81,100]
"""nums=[1,4,9,16,25,36,49,64,81,100]
heros=["ironman", "thor","superman","batman"]
i=0
while i< len(heros):
    print(heros[i])
    i +=1"""

#Search for a number x in this tuple using loop:
nums=[1,4,9,16,25,36,49,64,81,100]
x=36
i=0 #initialisation
while i<len(nums):
    if(nums[i]==x):
        print("Found", i)
    else:
        print("finding...")    
    i +=1

