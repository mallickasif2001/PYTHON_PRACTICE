# Write a programm to dispaly a person name, age and address in three diffrent lines.

name = "Md Asif"
age = 20
address = "Navi Nagar Kakrar"
print (name)
print (age)
print (address)


# Write a program to swap two variables
# Method 1
x = 12
y = 20

temp = x
print (temp)
x = y
print (x)
y = temp
print (y)
print ("value of X is", x)
print ("value of Y is", y)


# Method 2
a = 30
b = 40

#left,right = right,left
#    a,b     =     a,b
a,b = b,a
print (a)
print (b)


# Write a program to convert a float into integer.
x = 12.4
print (type(x))

x = int(x)
print (type(x))
print (x)


# Write program to take details from a student for ID-Card and then print it in diffrent lines.

""" name = input("Enter your name of the Student: ")
grade = input("Enter your Grade of the Student: ")
age = int(input("Enter your age of the Student: "))
roll = input("Enter your roll of the Student: ")
email = input("Enter your email of the Student: ")
phone_no = input("Enter your phone number of the Student: ")
print ("Student Identity Card")
print ("name: ", name)
print ("grade: ", grade)
print ("age: ", age)
print ("roll: ", roll)
print ("email: ", email)
print ("phone number: ", phone_no) """


# Write a program to take an user input as integer then convert it to float.

a = int(input("Enter a number here: "))
print (a)
print (type(a))
a = float(a)
print ("after conversion",a)
print (type(a))



