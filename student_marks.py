
print("Student Marks Calculator")

name = input("Enter student name: ")

maths = float(input("Enter Mathematics marks: "))
python_mark = float(input("Enter Python marks: "))
chemistry = float(input("Enter Chemistry marks: "))

total = maths + python_mark + chemistry
average = total / 3

print("\nName:", name)
print("Total:", total)
print("Average:", average)

if average >= 80:
    print("Grade: A")
elif average >= 60:
    print("Grade: B")
else:
    print("Grade: C")
