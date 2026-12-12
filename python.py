# import uuid
# students = [
#     {
#         "id": 1,
#         "name": "Ali",
#         "marks": 85
#     },
#     {
#         "id": 2,
#         "name": "Ahmed",
#         "marks": 90
#     }
# ]

# def add_stu():
#     name = input("Enter a student name: ").strip()
#     if not name:
#         print("Please enter name: ")
#         return
#     marks =int(input("Please enter marks: "))
#     if not marks:
#         print("please enter marks: ")
#         return
    
#     student ={
#         "id":str(uuid.uuid4()),
#         "name": name,
#         "marks": marks
#     }

#     students.append(student)


# add_stu()

# def view_stu():
#     for stu in students:
#         print("id", stu["id"])
#         print("name", stu["name"])
#         print("marks", stu["marks"])




# def search_stu(id):

#     for stu in students:
#         if stu["id"] == id:
#             print(f"student found {id}")
#             return 
#     else:
#         print("stu not found")





# def del_stu():
#     name = input("enter student name to be deleted")

#     for stu in students:
#         if name == stu["name"]:
#             students.remove(stu)
#             return
#     else:
#         print("studn not found")






# def update_details():

#     name = input("input stu name to update details: ")

#     for stu in students:
#         if name == stu["name"]:
#          new_name = input("enter new name: ")
#          stu["name"] = new_name
#          new_marks = int(input("enter new marks: "))
#          stu["marks"] = new_marks
#          return
#     else:
#         print(f"student {name} not found")




# def avg_marks():
#     total = 0

#     for stu in students:
#         print("marks", stu["marks"])
#         marks = stu["marks"]
#         total+= marks
#     avg = total/3

#     print("total", total, avg)
#     return avg







# def high():
#     high_marks = students[0]["marks"]
    
#     for stu in students:
#         if stu["marks"] > high_marks:
#             high_marks = stu["marks"]

#         print("stu", high_marks)





    
# class Student:
#     def __init__(self, name , sub1, sub2, sub3):
#         self.name = name
#         self.sub1 = sub1
#         self.sub2= sub2
#         self.sub3 = sub3

#     def avg(self):
#         return self.sub1 + self.sub2 + self.sub3 / 3

# stu1 = Student("asar", 45,32,56)

# avg_marks = stu1.avg()

# print(avg_marks)


class Account:
    def __init__(self, balance, no):
        self.balance = balance
        self.no = no

    def show_bal(self):
        print(f"Your account balance is: {self.balance} ")
    
    def add(self, amount):
        final = self.balance + amount
        print(f"your new is:{final} ")

    def minus(self, amount):
        final = self.balance - amount
        print(f"your new is:{final} " )


asar = Account(100, 200)

print(asar.show_bal())
print(asar.add(300))
print(asar.minus(300))




