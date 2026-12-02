# txt = open(r"files\text.txt","r",encoding="utf-8")

# print(txt.read())
# txt.close()

# txt = open(r"files\text.txt","w",encoding="utf-8")

# txt.write("hello")
# txt.close()

# txt = open(r"files\text.txt","a",encoding="utf-8")

# txt.write("Abolfazl\n")
# txt.write("Mehdi\n")
# txt.write("Ali\n")
# txt.close()

with open(r"files\text.txt","a",encoding="utf-8") as txt:
    txt.write("nazanin\n")