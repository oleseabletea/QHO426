#task1_write_file.py

name = input("Enter Name: ")
age = input("Enter Age: ")

file = open("data.txt","w")
file.write(f"{name},{age}\n")
file.close()

print("Student record saved successfully.")
