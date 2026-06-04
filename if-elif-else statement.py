# elif combination hai hamare else if ka
# elif means else if
# jab apko multiple condition satisfied hoti h.. yeah dekhna h..to yeah yeah nhi to wo last me agar kuch nhi hua to yeah definitaly hona he h..
"""In this case, the if condition is evaluated first. if it is false, the elif statement will be executed,
    if it also comes false then else statement will be executed.
    for multiple conditions, more elif statemnts are added.
    if condition:
      body of if
    elif condtion:
      body of elif
    else:
"""

marks = 10

if marks >= 90:
  print("you can go to a International trip")
elif marks >= 80 and marks < 90:
    print("you can go to a Domestic trip")
elif marks >= 70 and marks < 80:
    print("you can go to a nani home trip")
else:
    print("you can go to a hostel")

print("byee byeee")