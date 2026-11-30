
try:
    with open("student.txt", "r") as file:
        data = file.read()
        print("Student Names:")
        print(data)

except FileNotFoundError:
    print("Text file not found")

finally:
    print("Text file operation completed")



try:
    with open("student.txt", "a") as file:
        file.write("\nAjay")

    print("New student added successfully")

except Exception as e:
    print("Error:", e)