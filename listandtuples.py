# lists
marks = [94.40, 80.50, 69.87, 88.90, 76.50]
print(marks)
print(type(marks))
print(marks[0])
print(marks[4])

student = ["tanishka", 94.40, 117, 261109109]
print(student)
student[1] = 80.50
print(student[1])

#list length method

list = [1, 2, 5, 8]
list.append(3)
print(list)
list.sort()
print(list)
list.sort(reverse=True)
print(list)
list.reverse()
print(list)
list.insert(8, 7)
print(list)
list.pop(5)
print(list)
#tuples
tup = (1, 2, 3, 4, 5)
print(tup[2])
print(tup[4])

tup1 = (45, 56, 89, 32, 84, 67, 59)
print(tup1[1:5])

tup2 = (1, 2, 3, 4, 5)
print(tup2.index(3))

tup3 = (1, 2, 3, 4, 3, 3, 5)
print(tup3.count(3))

#practice 1

movies = []
mv1 = input("Enter 1st movie: ")
mv2 = input("Enter 2nd movie: ")
mv3 = input("Enter 3rd movie: ")
movies.append(mv1)
movies.append(mv2)  
movies.append(mv3)
print(movies)

#practice 2
list1 = [1, 2, 1]
list2 = [1, 2, 3]

list1_copy = list1.copy()
list1_copy.reverse()
if list1_copy == list1:
    print("The list is a palindrome.")
else:
    print("The list is not a palindrome.")