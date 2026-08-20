#Some basic function in list
#list.append() add one element at the end in the list
list=[2,1,3]
list.append(4)
print(list)

#list.sort() #sort in ascending order
list1=[9,8,2,5,6,3,14]
list1.sort()
print(list1)

#list.sort(reverse=True) sort in descending order  
list3=[7,6,1,2,89]
list3.sort(reverse=True)

print(list3)
list4=['t','r','x','w']
list4.sort()
print(list4) #jo character pahle aata hai wo sortint ke badd pahle aakar print hoga


#list.reverse() reverse the whole list
boys=["Anurag","Ankur","Drishan","Ayush"]
boys.reverse()
print(boys)

#list.insert(idx,el) #insert element at index
#it add ther element at particular index
#SYNTAX list.insert(idx,el)
fruits=["banana","orange","apple","grapes"]

fruits.insert(2,"guava")
print(fruits)
#ye particular index pe to element ko isert karega but previous particular element ko delete nhi karega balki use agle index pe print karwa dega'

#list.remove()
list5=[2,1,3,1]
list5.remove(3)
print(list5) 
#jo element likhoge whi remove kar dega

#list.pop() remove the element at particular index
list6=[1,5,3,7,8]
list6.pop(4)
print(list6)
print(list6[0:3])





