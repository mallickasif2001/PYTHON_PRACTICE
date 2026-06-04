# Identity operator are used to compare items to see if they are the same object with the same memory adresss.
# two type of idetity operators  is and is not
a  = 1234 # integer
b = "1234" # string
print ( a is b )

a  = 1234 # integer
b = 1234 # integer
print ( a is b )


a  = 1234
b = "1234"
print ( a is not b )

a  = 1234
b = 1234
print ( a is not b )