from functions.run_python_file import run_python_file

def test_main_no_input():
    print(
        run_python_file("calculator", "main.py")
    )

def test_main_addition():
    print(
        run_python_file("calculator", "main.py", ["3 + 5"])
    )

def test_main_tests_file():
    print(
        run_python_file("calculator", "tests.py")
    )

def test_main_outside_scope():
    print(
        run_python_file("calculator", "../main.py")
    )

def test_main_nonexistent_file():
    print(
        run_python_file("calculator", "nonexistent.py")
    )

def test_main_non_python_file():
    print(
        run_python_file("calculator", "lorem.txt")
    )

def main():
    test_main_no_input()
    test_main_addition()
    test_main_tests_file()
    test_main_outside_scope()
    test_main_nonexistent_file()
    test_main_non_python_file()

if __name__=="__main__":
    main()
