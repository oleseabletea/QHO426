import csv
with open (r'C:\Users\olese\Downloads\sample-simple.csv','r') as file:
    csv_reader = csv.reader(file)
    for data in csv_reader:
        print(data)
