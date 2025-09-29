
text_to_write = input("Enter text to write to the file: ")

with open("output.txt", "w") as file1:
    file1.write(text_to_write + "\n")
    print("Data successfully written to output.txt.")

text_to_write1=input("\nEnter additional text to append: ")
with open("output.txt", "a") as file1:
    file1.write(text_to_write1 + "\n")

with open("output.txt", "r") as file1:
    print("\nFinal content of output.txt:")
    s=file1.read()
    print(s)