try:
    with open("output.txt", "r") as file1:
        read_file = file1.read()
        print(read_file)
except FileNotFoundError:
    print("The file 'output.txt' was not found")