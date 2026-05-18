import os

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


class Teacher:
    def __init__(self, student_name, student_score, student_pass, student_SBD):
        self.student_name = student_name
        self.student_score = student_score
        self.student_pass = student_pass
        self.student_SBD = student_SBD
    
    def display_infor(self):
        return f"Name: {self.student_name} | score: {self.student_score} | {self.student_pass}"
    
class Student(Teacher):
    def __init__(self, student_name, student_score, student_pass, student_SBD):
        super().__init__(student_name, student_score, student_pass, student_SBD)

student_list = []

while True:
    clear_screen()
    try:
        employment = int(input(
            "\n=====================\n"
            "PLEASE CHOOSE OPTION"
            "\n=====================\n"
            "1) Student\n"
            "2) Teacher\n"
            "0) Exit\n"
            "Your option: "                   
                               ))
        
        if employment == 0:
            break
        elif employment == 2:
            while True:
                clear_screen()
                break

            name_teacher = input("Please enter your name: ")
            print(f"\nHELLO, Mrs.{name_teacher}")

            
            while True:    
                try:
                    option_for_teacher = int(input(
            "\n=====================\n"
            "PLEASE CHOOSE OPTION"
            "\n=====================\n"
            "1) Add Student\n"
            "2) Show Student\n"
            "0) Exit\n"
            "Your option: "                            
                                           ))
                    
                    if option_for_teacher == 0:
                        break
                    elif option_for_teacher == 1:
                            SBD = int(input("Enter SBD here: "))
                            name = input("Name student: ")
                            score = float(input("Score of student: "))
                            if score >= 5:
                                passed = "Pass"
                            elif score >= 0 and score < 5:
                                passed = "Not Pass"
                            else:
                                print("Error out of limited")
                            student = Student(name, score, passed, SBD)
                            student_list.append(student)
                            print("Successfull")
                            print(student.display_infor())
                        
                    elif option_for_teacher == 2:
                        if not student_list:
                            print("No students available.")
                        else:
                            print("\n=== Student List ===")
                            for stu in student_list:
                                print(stu.display_infor())
                except:
                    print("There is no option, Try again!!")

        elif employment == 1:
            while True:
                try:
                    SBD_input = int(input("Enter your SBD:"))
                    found = False
                    for SBD_stu in student_list:
                        #print(SBD_stu)
                        #print(student_list)
                        if SBD_stu.student_SBD == SBD_input:
                            print(SBD_stu.display_infor())
                            found = True
                            break
                    if not found:
                        print("Not Found")
                            

                except:
                    print("SBD not found")
                
                input("Please Enter to exit")
                break

    except:
        print("!Error out of option! TRY AGAIN")
        continue