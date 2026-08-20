#dictionar have differenr methods
#myDict.keys() return all outer keys not nested keys
student={
    "name":"Rahul Kumar",
    "subjects":{
        "phy":97,
        "chem":98,
        "math":95,
    }

}

print(student.keys())
#convert in list
print(list(student.keys()))
#convert in tuple
print(tuple(student.keys()))

#SECOND VALUES  myDict.values() #return all values
print(student.values())
#third is myDict.items()
#we can also print all items that is all pairs
print(student.items())
#myDict.get("keys") #return the keys according to values
print(student.get("name"))
print(student["name"])

#phir hame dusare method ki jaroorat kyu padi
#print(student.get("name2")) #no eroor return none values

#print(student["name2"]) # error


#myDict.update(newDict)#insert the specified items

student.update({"city":"delhi"})
print(student)