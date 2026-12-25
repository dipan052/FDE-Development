#Lists


contacts=["Diptadeep","Srijan","Soumavo"]
print(contacts[0])
print(contacts[1])
print(contacts[2])

contacts.append("Richik")
print(contacts)

contacts.append("Tuhin")
print(contacts)

contacts.remove("Tuhin")
print(contacts)

contacts.pop(1)
print(contacts)


#Dictionaries

bunty={
    
    "Name":"Bunty",
    "Age":22,
    "Gender":"Male",
    "Phone Number":1234567890
}

print(bunty["Age"])
print(bunty["Name"])
print(bunty["Gender"])
print(bunty["Phone Number"])

bunty["Place"]="Kolkata"
print(bunty)

bunty["Mother"]="Priya"
print(bunty)

bunty["Aadhar"]="2488-789-2425"
print(bunty)

bunty["Place"]="Howrah"
print(bunty)

del bunty["Place"]
del bunty["Aadhar"]
del bunty["Mother"]

print(bunty)

bunty.pop("Age")
print(bunty)


#Contact_list

contacts_dict=[
    {
        "name":"Diptadeep",
        "phone":1234567890,
        "email":"abc@gmail.com"

    },
    {
        "name":"Srijan",
        "phone":1234567890,
        "email":"srijan@gmail.com"
    },
   
]

print(contacts_dict[0]["phone"])
print(contacts_dict[1]["phone"])

print(contacts_dict[0]["name"])
print(contacts_dict[1]["name"])