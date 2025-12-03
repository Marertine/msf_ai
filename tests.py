# tests.py

from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content


def main():
    print("What files are in the root?")
    print(get_files_info("directory", "."))

    print("What files are in the pkg directory?")
    print(get_files_info("calculator", "pkg"))

    #print("Result for '/bin' directory:")
    #print(get_files_info("calculator", "/bin"))

    #print("Result for '../' directory:")
    #print(get_files_info("calculator", "../"))

    #print("Result for 'lorem.txt':")
    #print(get_file_content("calculator", "lorem.txt"))

    #print("Result for 'main.py':")
    #print(get_file_content("calculator", "main.py"))

    #print("Result for 'pkg/calculator.py':")
    #print(get_file_content("calculator", "pkg/calculator.py"))

    #print("Result for '/bin/cat':")
    #print(get_file_content("calculator", "/bin/cat"))

    #print("Result for 'pkg/does_not_exist.py':")
    #print(get_file_content("calculator", "pkg/does_not_exist.py"))


if __name__ == "__main__":
    main()