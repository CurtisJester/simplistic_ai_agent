from functions.write_file import write_file

working_directory = "calculator"


def test_write_file_1():
    print(write_file(working_directory, "lorem.txt", "wait, this isn't lorem ipsum"))


def test_write_file_2():
    print(
        write_file(working_directory, "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    )


def test_write_file_3():
    print(write_file(working_directory, "/tmp/temp.txt", "this should not be allowed"))


def main():
    test_write_file_1()
    test_write_file_2()
    test_write_file_3()


if __name__ == "__main__":
    main()
