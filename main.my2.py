age = 28
if age >= 18:
    print("Youre an adult.")
elif age >= 13:
    print("Youre a teenager.")
else:
    print("Youre a child.")

skills = ["Python", "Bash", "Docker"]
for skill in skills:
    print("Learning:", skill)

counter = 0
while counter < 3:
    print("Counter is:", counter)
    counter += 1

users = ["Admin", "Guest", "Bar"]
for user in users:
    if user == "Admin":
        print("Welcome Administrator!")
    else:
        print(f"Hello, {user}!")

grid = [
    [0, 1, 2 ,3],
    [4, 5, 6, 7],
    [8, 9, 10, 11]
]

for row_index, row in enumerate(grid):
    for col_index, value in enumerate(row):
        print(f"Position({row_index},{col_index}) contains: {value}")

print("\nGreat job! You've successfully worked with loops and conditionals.")
print("Run this script with: python main.py")
print("Check your implementation against the validation checklist in the README.md") 
