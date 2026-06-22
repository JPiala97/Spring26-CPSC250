"""
Based on lint_test.py from https://justinnhli.com
"""

import unittest
import sys

from contextlib import redirect_stdout
from io import StringIO
#from os import chdir
from os.path import exists, expanduser, realpath
from textwrap import indent, dedent

from pylint.epylint import py_run

# lint checks taken from
# https://pylint.readthedocs.io/en/latest/technical_reference/features.html#python3-checker-messages


class TestPyLint(unittest.TestCase):
    """
    Test class for our Lint checker
    """
    def setUp(self):
        self.__path = "src/"

    def lint_test(self, filepath):
        """Lint a python file.

        This function will use Pylint to check a Python file for code quality
        issues. If no issues are found, the function returns True. If any issues
        are found, the Pylint output is printed, and the function returns False.

        Parameters:
            filepath (str): The path to the file to lint.

        Returns:
            bool: True if the linter didn't find any issues, false otherwise.
        """

        file_path = realpath(expanduser(filepath))
        if not exists(file_path):
            print(f"Failed to find {filepath}")
            self.fail(msg='failed to PyLint '+filepath)

        passed = False
        try:
            command_string = " ".join([
                file_path,
                "--msg-template='Line {line}, column {column}: {msg}'",
                ])

            (pylint_stdout, pylint_stderr) = py_run(command_string, return_std=True)

        except Exception as exc:
            print("-----------")
            print("Exception: ", exc)
            print("-----------")
            print("-----------")
            self.fail(msg='failed to PyLint '+filepath)


        actual_output = pylint_stdout.read().strip()
        actual_error  = pylint_stderr.read().strip()
        actual_output = actual_output.replace("\x1b[0m", "")  # Remove string coloring
        actual_output = actual_output.strip()
        lines = actual_output.splitlines()
        lint_passed = len(lines) == 2  # --- and rating
        passed = lint_passed and (actual_error == '')

        if passed:
            return True
        else:
            transcript = '\n'.join(actual_output.splitlines()[1:])
            msg_str = dedent('''\n
There are some coding style issues with\n  {}:
{}
            ''').format(filepath, indent(transcript, '    '))
            #print(msg_str)
            self.fail(msg_str)
            return False

    def test_list_methods(self):
        self.lint_test(self.__path+"list_methods.py")

    def test_homework(self):
        self.lint_test(self.__path+"homework.py")

if __name__ == '__main__':
    unittest.main()
