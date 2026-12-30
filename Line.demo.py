import matplotlib.pyplot as plt
students = ["poornima ","Rishi","Anu","Ravi"]
hours = [10,8,12,6]
#create line plot
plt.plot(students,hours,color="red",linewidth=2,linestyle="--",marker="o")

plt.title("Student Study Hours")
plt.xlabel("Student Names")
plt.ylabel(" Study Hours")
#Display chart
plt.show()
