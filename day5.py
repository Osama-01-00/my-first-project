person = {
    "name": "Osama",
    "age": 21,
    "city": "Muscat"
}

print(person["name"])
print(person["age"])

person["job"] = "Developer"
print(person)


for key, value in person.items():
    print(key, ":", value)

    print(person.get("name"))
    print(person.get("salary"))
    print("age" in person)