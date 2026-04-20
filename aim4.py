#For loop programs
# program 1
print("program 1")
for i in range(1,11):
    print(i)
# program 2
print("program 2")
n = 5 
for i in range(1,11):
   print(f"{n} x {i} = {n*i}")
# Data visualization programs using matplotlib
print("Data visualization program 1")

import matplotlib.pyplot as plt

subjects = ["Maths", "Science", "English", "Hindi", "computer"]
marks = [85, 90, 75, 80, 95]
plt.bar(subjects, marks, color = "skyblue")
plt.title("Student Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()
#Data visualization program 2
print("Data visualization program 2")

import matplotlib.pyplot as plt

languages = ["Python", "Java", "C++", "Javascript"]
usage = [40, 25, 20, 15]

plt.pie(usage, labels=languages, autopct="%1.1f%%")
plt.title("Popular Programming Languages")
plt.show()