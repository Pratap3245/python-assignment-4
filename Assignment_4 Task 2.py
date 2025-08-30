def file_operations(filename="output.txt"):
    # Step 1:
    text = input("Enter text to write to the file: ")
    with open(filename, "w") as file:
        file.write(text + "\n")
    print(f"Data successfully written to {filename}.")

    # Step 2:
    more_text = input("Enter additional text to append: ")
    with open(filename, "a") as file:
        file.write(more_text + "\n")
    print("Data successfully appended.")

    # Step 3:
    print(f"\nFinal content of {filename}:")
    with open(filename, "r") as file:
        print(file.read())

file_operations()