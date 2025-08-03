name = "Bar"
age = 28
height = 1.83
is_hungry = True
skills = ["Problem Solver" , "Fast Learner" , "Team Player" , "Root"]

person = {
    "name" : name,
    "age" : age,
    "skills" : skills
}

print("person is: ", person)

print("In 5 years, my age will be:" , age + 5 )

print("I have", len(skills), "skills.")

print("First skill:", skills[0])

print("Name in uppercase:" ,name.upper())
print("Name in lowercase:" ,name.lower())

skills.append("Skiller")
print("Updated skills list:" , skills)

person["height"] = height
print("Updated person dictionary:" , person)

print("\nOnce you're done, run this file with: python main.py")
print("Check your output against the validation checklist in the README.md")