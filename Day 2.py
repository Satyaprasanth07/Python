#If Condition
#marks=30
#if marks >=35:
 #   print("Then I will allow to my calss")
#attendance = int(input("Enter the number"))
#if attendance >=75:
 #   print("You Will be able to write an exams")#

#Else Condition
#hall_ticket = False
#if id_card and hall_ticket:
 #   print("I will allow to write Examination")
#else:
 #   print("I will not allow to write Examination")
#cgpa = float(input("Enter the cgpa"))
#backlogs = 0
#if cgpa >= 7.5 and backlogs == 0:
 #   print("They are elegible for placements")
#else:
 #   print("They are not elegible for placements")
#number =float(input("Enter the number"))
#if number >=1.0:
 #   print("Given number is Prime")
#else:
   # print("Given number is not prime")

#if else if condition 
#marks = int(input("Enter the marks"))
#if marks >= 90:
 #   print("Outstanding")
#elif marks>=80:
 #   print("A Grade")
#elif marks>=70:
 #   print("B Grade")
#elif marks>=60:
 #   print("C Grade")
#elif marks>=50:
 #   print("D Grade")
#elif marks >=40:
 #   print("E Grade")
#else:
 #   print("Fail")

#Nested else
#username = input("Enter the user name")
#password = input("Enter the password")
#if username == "Prasanth":
 #   if password == "Bubu@123":
  #      print("Login Successfully")
   # else:
    #    print("Invalid password")
#else:
 #   print("Invalid user name")

cgpa = float(input("Enter the cgpa"))
back_logs=int(input("Enter the number"))
if cgpa >= 7.5:
    if back_logs==0:
        print("Elegibility")
    else:
        print("clear the backlogs")
else:
    print("cgpa is low 7.5")
