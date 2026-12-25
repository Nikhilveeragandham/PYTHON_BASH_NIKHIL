content = """Python File Handling Assignment

Name: Nikhil
Topic: Writing Data to a File

This file was created using Python.
The open() function opens the file.
The write() function writes content into the file.

Task 3 completed successfully!
"""

file = open("student_data.txt", "w")
file.write(content)
file.close()

print("File created successfully!")
print("Content written to student_data.txt")
