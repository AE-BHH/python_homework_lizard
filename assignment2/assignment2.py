import traceback
import csv
import os
import custom_module
from datetime import datetime


# Task 2
def read_employees():
    try:
        empl_dict = {}
        rows_list = []

        with open("../csv/employees.csv", "r") as file:
            rows = csv.reader(file)
            first_row = True

            for row in rows:
                if first_row:
                    empl_dict["fields"] = row
                    first_row = False
                else:
                    rows_list.append(row)

        empl_dict["rows"] = rows_list

        return empl_dict

    except Exception as e:
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()
        for trace in trace_back:
            stack_trace.append(
                f"File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}"
            )
        print(f"Exception type: {type(e).__name__}")
        message = str(e)
        if message:
            print(f"Exception message: {message}")
        print(f"Stack trace: {stack_trace}")


employees = read_employees()
# print(employees)


# Task 3
def column_index(text):
    req_index = employees["fields"].index(text)

    return req_index


employee_id_column = column_index("employee_id")
# print(employee_id_column)


# Task 4
def first_name(row_num):
    col_index = column_index("first_name")
    print(col_index)
    row_data = employees["rows"][row_num][col_index]

    return row_data


print(first_name(1))


# Task 5
def employee_find(employee_id):

    def employee_match(row):
        return int(row[employee_id_column]) == employee_id

    matches = list(filter(employee_match, employees["rows"]))

    return matches


print(employee_find(5))


# Task 6
def employee_find_2(employee_id):
    matches = list(
        filter(
            lambda row: int(row[employee_id_column]) == employee_id, employees["rows"]
        )
    )
    return matches


print(employee_find_2(5))


# Task 7
def sort_by_last_name():
    employees["rows"].sort(key=lambda row: row[column_index("last_name")])
    return employees["rows"]


sort_by_last_name()
print(employees)


# Task 8
def employee_dict(row):
    result = {}
    for i, field in enumerate(employees["fields"]):
        if field != "employee_id":
            result[field] = row[i]
    return result


print(employee_dict(employees["rows"][2]))


# Task 9
def all_employees_dict():
    all_employee_list = {}

    employee_id_index = column_index("employee_id")

    for row in employees["rows"]:
        employee_id = row[employee_id_index]
        all_employee_list[employee_id] = employee_dict(row)

    return all_employee_list


print(all_employees_dict())


# Task 10
def get_this_value():
    return os.getenv("THISVALUE")


print(get_this_value())


# Task 11
def set_that_secret(new_secret):
    custom_module.set_secret(new_secret)


set_that_secret("YellowStone")
print(custom_module.secret)


# Task 12
def read_minutes():
    minute1 = {}
    minute2 = {}
    try:
        with open("../csv/minutes1.csv", "r", newline="") as file1:
            reader1 = list(csv.reader(file1))
            minute1["fields"] = reader1[0]
            minute1["rows"] = [tuple(row) for row in reader1[1:]]
    except Exception as e:
        print(f"Operation failed: {e}")

    try:
        with open("../csv/minutes2.csv", "r", newline="") as file2:
            reader2 = list(csv.reader(file2))
            minute2["fields"] = reader2[0]
            minute2["rows"] = [tuple(row) for row in reader2[1:]]
    except Exception as e:
        print(f"Operation failed: {e}")

    return minute1, minute2


minutes1, minutes2 = read_minutes()
# print(minutes1, minutes2)


# Task 13
def create_minutes_set():
    set1 = set(minutes1["rows"])
    set2 = set(minutes2["rows"])

    union_set = set1.union(set2)
    return union_set


minutes_set = create_minutes_set()
print(minutes_set)


# Task 14
def create_minutes_list():
    minutes_list = list(minutes_set)
    minutes_list = list(
        map(lambda row: (row[0], datetime.strptime(row[1], "%B %d, %Y")), minutes_list)
    )
    return minutes_list


minutes_list = create_minutes_list()
print(minutes_list)


# Task 15
def write_sorted_list():
    minutes_list.sort(key=lambda x: x[1])
    converted_date_minutes_list = list(
        map(lambda row: (row[0], datetime.strftime(row[1], "%B %d, %Y")), minutes_list)
    )

    with open("./minutes.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(minutes1["fields"])
        writer.writerow(converted_date_minutes_list)

    return converted_date_minutes_list


write_sorted_list()
