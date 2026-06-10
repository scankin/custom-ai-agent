import unittest
from functions.run_python_file import run_python_file

class TestRunPython(unittest.TestCase):
    def test_run_calculator(self):
        print(run_python_file("calculator", "main.py"))

    def test_run_calculator_addition(self):
        print(run_python_file("calculator", "main.py", ["3 + 5"]))
    
    def test_run_calculator_tests(self):
        print(run_python_file("calculator", "tests.py"))

    def test_run_out_of_scope(self):
        print(run_python_file("calculator", "../main.py"))

    def test_run_non_existent(self):
        print(run_python_file("calculator", "nonexistent.py"))
    
    def test_run_non_python(self):
        print(run_python_file("calculator", "lorem.txt"))

if __name__ == "__main__":
    unittest.main()