#Practice dictionaries, lists, loops, and averages.
#Ask the user for at least 3 students.

#Each student gets 3 grades.

#Store in a dictionary:

#students = {
#    "Ali": [80, 90, 70],
#    "Ayşe": [85, 75, 95],
#    "Mehmet": [60, 70, 65]
#}
#Print each student’s average.

#Extra: Show the student with the highest average.

students = {}
av = {}
gr = []
for i in range(3):
    name=input(f"Enter the name of student {i+1}: ")
    students[name]=[]
for name in students:
    grades=[]
    for j in range(3):
        grade=float(input(f"Enter the {j+1}. grade for {name}: "))
        students[name].append(grade)
for name in students:
    av[name] = 0
    sum = 0
    for i in range(3):
        sum += students[name][i]
    average = sum / 3
    av[name] = average
    gr.append(average)
    print(f"{name}'s average is: {average}")
gr.sort(reverse=True)
highest_ave= gr[0]
for name in av:
    if av[name] == highest_ave:
        print(f"The student with the highest average is: {name} with an average of {highest_ave}")