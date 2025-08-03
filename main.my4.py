import csv
from pathlib import Path
base_dir = Path(__file__).parent
input_path = base_dir / "input.txt"
try:
    with input_path.open("r") as file:
        content = file.read()
        print(content) 

except FileNotFoundError:
    print("Error")




with open("output.txt", "w") as file:
    file.write("First line Task 2 \n")

base_dir2 = Path(__file__).parent
output_path = base_dir2 / "output.txt"
with output_path.open("r") as file:
        content2 = file.read()
        print(content2) 


with open("output.txt", "a") as file:
    file.write("Second line Task 3 \n")

with output_path.open("r") as file:
        content2 = file.read()
        print(content2)


try:
    with input_path.open("r") as file:
         for idx, line in enumerate(file, start=1):
              print(f"Line {idx}: {line.strip()}")

except FileNotFoundError:
    print("Error")



csv_filename = "data.csv"
with open(csv_filename, "w", newline="") as csvfile:
     writer = csv.writer(csvfile)
     writer.writerow(["name", "age", "city"])
     writer.writerow(["Bar", "28", "Madrid"])
     writer.writerow(["Don", "20", "LA"])
     writer.writerow(["Ivy", "15", "Vegas"])

with open(csv_filename, "r") as file:
     for line in file:
          print(line.strip())

with open(csv_filename, "r") as file:
     reader = csv.DictReader(file)
     for row in reader:
          print(f"{row['name']} is {row['age']} years old from {row['city']}")
          
     
