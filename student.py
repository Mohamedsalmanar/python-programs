# # class Student:
# #     name = "Salman"
# # stu = Student()
# # print(stu.name) 

# class Car:
#     def __init__(abc, name):
#         abc.name = name
#         print(f"{abc.name} is added")

# c1 = Car("Citroen")
# c2 = Car("Maruti")


class Student:
    @staticmethod
    def welcome():
        print("Welcome to class")
    def __init__(self, math, science, social):
        self.math = math
        self.science = science
        self.social = social
    
    def average(self):
        print((self.math + self.science + self.social)/3)

stu1 = Student(10,20,30)
Student.welcome()
stu1.average()