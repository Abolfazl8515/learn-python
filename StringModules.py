import string as str

# print(str.ascii_uppercase)
# print(str.ascii_lowercase)
# print(str.ascii_letters)
# print(str.digits)
# print(str.punctuation)
# print(str.printable)

# txt = "abolfazl boorbooRy"
# txt2=str.capwords(txt)
# print(txt2)
temp1 = str.Template("Answer is : $x > $y")

str1=temp1.substitute(x=23,y=12)
print(str1)