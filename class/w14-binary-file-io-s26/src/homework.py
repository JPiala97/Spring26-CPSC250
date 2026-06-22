import struct
import os


def read_attributes(file_path, format):
    """
    Given a binary file written using struct.pack() with the given format,
    return the number of bytes in the file and the number of bytes in each chunk.

    :param file_path:
    :param format: a string with the format of the data in the struct
    :return: tuple with the number of bytes in file and the number of bytes written in each chunk
    """
    pass


def read_binary_file(file_path):
    """

    Read a binary file that is formatted using little endian format and that has one integer and 3 doubles in that order.
    Return 4 lists (In the same order that you read the columns).

    :param file_path:
    :return:
    """
    pass


if __name__ == '__main__':
    print(read_attributes(os.path.join("data", "binary.dat"), ">iid"))
    print(read_binary_file(os.path.join("data", "binary.dat")))
