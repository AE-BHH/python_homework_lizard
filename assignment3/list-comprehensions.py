# Task 3

import csv

with open("../csv/employees.csv", "r") as file:
    reader = csv.reader(file)
    reader = list(reader)

    employee_list = [row[1] + " " + row[2] for row in reader[1:]]
    print(employee_list)
    employee_list = employee_list

    filtered_employee_list = [name for name in employee_list if "e" in name.lower()]
    print(filtered_employee_list)
