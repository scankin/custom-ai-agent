import unittest

from functions.get_files_info import get_files_info

class TestGetFiles(unittest.TestCase):
    def test_current(self):
        result = get_files_info("calculator", ".")
        success_message = """Result for . directory:
- tests.py: file_size=1353, is_dir=False
- main.py: file_size=740, is_dir=False
- pkg: file_size=160, is_dir=True"""
        print(result)

        self.assertEqual(result, success_message)

    def test_pkg(self):
        result = get_files_info("calculator", "pkg")
        success_message = """Result for pkg directory:
- render.py: file_size=403, is_dir=False
- __pycache__: file_size=128, is_dir=True
- calculator.py: file_size=1752, is_dir=False"""
        print(result)

        self.assertEqual(result, success_message)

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