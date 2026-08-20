#DICTIONARY
#Dictionary are used to store data values in key:value pairs
#They are unordered , mutable(changable) and don't allows to duplicate keys
# Key=word; and value=Meaning
   #Word:Meaning
   #example in dictionary we can create multiple key values
    
dict={
    "name":"Anurag",
    "CGPA":9.6,
    "marks":[96,97,95],
    "is adult": True,


}
print(type(dict))
#we can accsess the value individually
print(dict["name"])
print(dict["CGPA"])
print(dict["marks"])
#in dictionary we can store different data types
#IN DICTIONARY WE CAN ALSO STORE STORE LIUST AND TUPLES
#we can chane the key value also
#for example
dict["name"]="Shradha"
#we can also add new values
dict["surname"]="Khapra"
print(dict)