import unittest

from functions.get_files_info import get_files_info

class TestGetFiles(unittest.TestCase):
    def test_current(self):
        result = get_files_info("calculator", ".")
        print(result)
        self.assertEqual(result, f'Success: "." is within the working directory')

    def test_bin(self):
        result = get_files_info("calculator", "/bin")
        print(result)
        self.assertEqual(result, f'Error: Cannot list "/bin" as it is outside the permitted working directory')

    def test_parent(self):
        result = get_files_info("calculator", "../")
        print(result)
        self.assertEqual(result, f'Error: Cannot list "../" as it is outside the permitted working directory')

    def test_main(self):
        result = get_files_info("calculator", "main.py")
        print(result)
        self.assertEqual(result, 'Error: "main.py" is not a directory')

if __name__ == "__main__":
    unittest.main()