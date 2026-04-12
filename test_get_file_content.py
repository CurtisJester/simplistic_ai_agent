from functions.get_file_content import get_file_content


def test_get_file_content():
    print(get_file_content("calculator", "lorem.txt"))


def test_get_main():
    print(get_file_content("calculator", "main.py"))


def test_get_pkg_calc():
    print(get_file_content("calculator", "pkg/calculator.py"))


def test_get_bin_cat():
    print(get_file_content("calculator", "/bin/cat"))


def test_pkg_nonexistent():
    print(get_file_content("calculator", "pkg/does_not_exist.py"))


def main():
    test_get_file_content()
    test_get_main()
    test_get_pkg_calc()
    test_get_bin_cat()
    test_pkg_nonexistent()


if __name__ == "__main__":
    main()
