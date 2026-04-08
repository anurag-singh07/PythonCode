#Wap to ask the user to enter the name of their3 favourite movies and store them in a list
"""movies=[]
mov1=input("Enter 1st movies:")
mov2=input("Enter 2nd movies:")
mov3=input("Enter 3rd movies:")
movies.append(mov1)
movies.append(mov2)
movies.append(mov3)
print(movies)"""

#WAP to check the elemnent in a list contain is palindrome ir not
#palindrome are those which are appear same from start to end

list1=[1,2,3]

copy_list1=list1.copy()
copy_list1.reverse()
if(copy_list1==list1):
    print("palindrome")
else:
    print("Not palindrome")
