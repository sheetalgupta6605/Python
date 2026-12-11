# Q2. Accept the marks of six students and display
#     them in ascending order.
marks=[]

m1=int(input("Enter marks of student1: "))
marks.append(m1)

m2=int(input("Enter marks of student2: "))
marks.append(m2)

m3=int(input("Enter marks of student3: "))
marks.append(m3)

m4=int(input("Enter marks of student4: "))
marks.append(m4)

m5=int(input("Enter marks of student5: "))
marks.append(m5)

m6=int(input("Enter marks of student6: "))
marks.append(m6)

marks.sort()
print(marks)