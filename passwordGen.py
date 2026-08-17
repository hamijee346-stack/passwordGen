import random
import string

pass_len = 12
charVal = string.ascii_letters + string.digits + string.punctuation

password = ""
for i in range(pass_len):
    password += random.choice(charVal)

print("your random password is : ", password)  

#OR 

# import random
# import string

# pass_len = 12
# charVal = string.ascii_letters + string.digits + string.punctuation

# #list comprehension
# result = "".join([random.choice(charVal) for i in range(pass_len)])

# print("your random password is : ", result) 