import unittest

from functions.get_file_content import get_file_content

class TestGetFileContents(unittest.TestCase):

    def test_max_char(self):
        result = get_file_content("calculator", "lorem.txt")
        print(f"lorem.txt length: {len(result)}")
        print(f"lorem.txt truncated: {'truncated' in result}")

    def test_main_file(self):
        result = get_file_content("calculator", "main.py")
        print(result)

    def test_calculator_package(self):
        result = get_file_content("calculator", "pkg/calculator.py")
        print(result)

    def test_non_existing_dir(self):
        result = get_file_content("calculator", "/bin/cat")
        expected = f'Error: Cannot read "/bin/cat" as it is outside the permitted working directory'
        print(result)


    def test_non_existing_file(self):
        result = get_file_content("calculator", "pkg/does_not_exist.py")
        expected = f'Error: File not found or is not a regular file: "pkg/does_not_exist.py"'
        print(result)



if __name__ == "__main__":
    unittest.main()