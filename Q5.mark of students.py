# Q1. WAP TO CALCULATE THE PERCENTAGE OF STUDENT BASED ON MARKS OF ANY 5 SUBJECTS?

subject1 = float(input(" marks for Subject 1 (out of 100): "))
subject2 = float(input(" marks for Subject 2 (out of 100): "))
subject3 = float(input(" marks for Subject 3 (out of 100): "))
subject4 = float(input(" marks for Subject 4 (out of 100): "))
subject5 = float(input("marks for Subject 5 (out of 100): "))
total_marks = subject1 + subject2 + subject3 + subject4 + subject5
print("\nTotal marks : total_marks")

max_total_marks = 5 * 100  

percentage = (total_marks / max_total_marks) * 100
print("Percentage: percentage:%")
