try:
    file_name=input("Enter file name: ")
    with open(file_name, "r") as file:
        content=file.read()
        print(content)
except FileNotFoundError:
    print("Error: File not found.")
except PermissionError:
    print("Error: You do not have permission to read this file.")

finally:
    print("File operation attempted.")