import matplotlib.pyplot as plt # type: ignore
import numpy as np
students = ['Sana','Eshaal','Arisha']
marks = [20,30,50]
percentage = []
for mark in marks:
    per = (mark/50)*100
    percentage.append(per)
print("The percentage is",percentage)

def showgraph():
    plt.plot(students,marks,marker = 'o',ms = 20, mec = 'r')
    plt.xlabel("Names of students")
    plt.ylabel("Marks of the students")
    plt.title("Marks")
    plt.show()
showgraph()
def BAR():
    plt.bar(students,percentage) 
    plt.xlabel("Names of students")
    plt.ylabel("percentage of the students")
    plt.title("Percentage")
    plt.show()
BAR()
