from functions.write_file import write_file

if __name__ == "__main__":
    print("Result for 'lorem.txt' file:")
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    print("")

    print("Result for 'pkg/morelorem.txt' file:")
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print("")

    print("Result for '/tmp/tmp.txt' file")
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
    print("")

