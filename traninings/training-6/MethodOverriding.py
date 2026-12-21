from collections import UserString

class MyString(UserString):
    def reverse(self):
        return self.data[::-1]

    def insert(self, index, value):
        return MyString(
            self.data[:index] + value + self.data[index:]
        )

text = MyString("Abolfazl")

print(text.reverse())
print(text.insert(2, "123"))