#using for
#Print the element of the following list using a loop]
"""nums=[1,4,9,16,25,36,49,64,81,100]

for el in nums:
    print(el)"""

#Search for a number  x in this tupl using loop:
nums=[1,4,9,16,25,36,49,64,81,100,49]

x=49
idx=0
for el in nums:
    if(el==x):
        print("number found at idx",idx )
    idx+=1    
