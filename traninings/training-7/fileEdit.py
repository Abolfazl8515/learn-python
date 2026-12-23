import os
with open("files/files_in_python.txt", "r") as file:
    fileData = file.read()
    os.mkdir("NewFolder")
    editData = fileData.replace("inbuilt", "built-in")
    with open("NewFolder/files_in_python_edit.txt", "w") as editedFile:
        editedFile.write(editData)