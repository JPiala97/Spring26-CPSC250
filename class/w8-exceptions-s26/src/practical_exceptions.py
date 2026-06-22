
from given.person import Person
from given.cnu_person import CNUPerson
from given.student import Student
import os
import csv


def convert_data(sample_user_input):
    """
    Given a list of simulated user input that are supposed to be numbers return a list of integers.
    If the value is unable to be convert it to an integer do not add it to the list of integers.

        Note: You should be catching exceptions here! Do not try to check the type!

    :param sample_user_input: A list
    :return: a list of integers
    """
    numbers = []
    for sample in sample_user_input:
        try:
            numbers.append(int(sample))
        except Exception:
            print(f"Was not able to convert {sample} to an integer")

    return numbers


def safe_open_text(file_path):
    """
    Given a filepath return an opened file handle in write text mode or raise a FileExistsError exception if the file exists!

    Note: Use the os module to check to see if the file exists!

    :param file_path:
    :return: file
    """
    if os.path.exists(file_path):
        raise FileExistsError(f'File exists! Cannot open. {file_path}')
    else:
        return open(file_path, 'wt')


def read_in_people(file_path):
    """
    Using the Person, CNUPerson and Student classes in the given folder,
    we will be opening a csv text file and creating instances based upon the input data.
    We must be prepared to handle exceptions that may arise when working with these classes.

    Hint:
         - You will need to use the try and except blocks to handle the exceptions.
         - You can use the number of columns in the csv file to determine which class to use.

    Note:
    The Person, CNUPerson and Student classes in the given folder are slightly different than the ones in that
    we have used in the past so please pay attention to the differences! In particular, the Person class requires valid first and last names.

    :param file_path
    :return: a list of instances of Person, CNUPerson, and Student
    """
    people = []
    with open(file_path) as file:
        for data in csv.reader(file):
            try:
                if len(data) == 2:
                    people.append(Person(data[0], data[1]))
                elif len(data) == 3:
                    people.append(CNUPerson(data[0], data[1], data[2]))
                elif len(data) == 4:
                    people.append(Student(data[0], data[1], data[2], float(data[3])))
            except Exception:
                print('Could not create an instance of person to add to the list')
    return people


if __name__ == '__main__':
    sample_data = [1, 5, 7, "9", "eleven"]
    expected = [1, 5, 7, 9]
    actual = convert_data(sample_data)
    print("Expected:", expected)
    print("Actual:", actual)

    try:
        file = safe_open_text(os.path.join("data", "safe_open_test_file.txt"))
        file.close()    # Remember, always close the file!
    except FileExistsError as e:
        print(e)
    except Exception:
        print("Something went wrong, you raised the wrong exception?")

    # Read in the people from the csv file.
    people = read_in_people(os.path.join("data", "people.txt"))
    for person in people:
        print(person)

    # Read in the people from the csv file. This time survey_data.txt has missing data that will raise an exception (that you should handle).
    people = read_in_people(os.path.join("data", "survey_data.txt"))
    for person in people:
        print(person)