import os
import struct
import csv
import numpy as np


def write_csv_as_binary(file_name, folder_name="data"):
    """
    Read in data from csv file, and resave as binary
    :param folder_name:
    :param file_name:
    :return: seconds, nanoseconds, signal_data data from csv file as lists
    """

    seconds = []
    nanoseconds = []
    signal_data = []
    file_path = os.path.join(folder_name, file_name + ".csv")
    with open(file_path, mode='r', newline='', encoding='utf-8') as csv_file:
        line_reader = csv.reader(csv_file, delimiter=',')
        for line in line_reader:
            # print(line)
            if len(line) > 0:
                seconds.append(int(line[0]))
                nanoseconds.append(int(line[1]))
                signal_data.append(float(line[2]))

    print("First:", seconds[0], nanoseconds[0], signal_data[0])
    print("Last :", seconds[-1], nanoseconds[-1], signal_data[-1])

    # Now pack the data into a byte array
    # https://docs.python.org/3/library/stdtypes.html#bytearray
    # Using struct
    # https://docs.python.org/3/library/struct.html

    # @fixme

    my_bytearray = bytearray()
    for i, second in enumerate(seconds):
        my_bytearray.extend(struct.pack('>iid', second[i], nanoseconds[i], signal_data[i]))

    data_size = len(my_bytearray)
    chunk_size = struct.calcsize('iid')

    with open(os.path.join(folder_name, file_name + ".dat"), "wb") as file:
        file.write(my_bytearray)

    return seconds, nanoseconds, signal_data
    
    ## Now open a file for writing binary data ("wb") and write the byte array
    # @fixme

    # Return the data we read in from csv
    return seconds, nanoseconds, signal_data


def read_binary(file_name, folder_name="data"):
    """
    Read binary file data
    :param folder_name:
    :param file_name: filename
    :return: seconds, nanoseconds, signal_data data from csv file as lists
    """
    with open(os.path.join(folder_name, file_name + ".dat"), "rb") as file2:
        print("opened file", file2.name, '....')
        my_bytearray = bytearray(file2.read())

    print('read', len(my_bytearray), 'bytes')

    chunk_size = struct.calcsize('iid')
    seconds = []
    nanoseconds = []
    signal_data = []

    for i in range(len(my_bytearray)//chunk_size):
        data = struct.unpack('iid', my_bytearray[i*chunk_size:(i+1)*chunk_size])
        seconds.append(data[0])
        nanoseconds.append(data[1])
        signal_data.append(data[2])

    print("First", seconds[0], nanoseconds[0], signal_data[0] )
    print('Last', seconds[-1], nanoseconds[-1]. signal_data[-1])
    return seconds, nanoseconds, signal_data


def convert_data(seconds, nanoseconds, signal_data):
    """
    Convert epoch timestamp into zero referenced float
    :param signal_data:
    :param seconds: whole seconds since Jan 1, 1970
    :param nanoseconds: nanoseconds since whole second
    :return: time and signal_data as two float numpy arrays
    """
    return np.array(seconds) - seconds[0] + 1e-9 * np.array(nanoseconds), np.array(signal_data)


