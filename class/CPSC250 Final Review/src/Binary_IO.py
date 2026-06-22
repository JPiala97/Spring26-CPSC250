"""
i = integer  (4 bytes)
f = float
d = double (bigger float / 8 bytes)
s = string (bytes)
wb = write binary
rb = read binary

Difference between read_bin_data and chunk_based_reading:
read_bin_data → single struct
chunk_based_reading → multiple structs (loop + calcsize)
"""
import struct

def write_bin_data():
    with open("file.bin", 'wb') as file:
        data = struct.pack("if", 10, 3.5)
        file.write(data)


def read_bin_data():
    #Reads a bin file containing only ONE record / assuming only one record exists
    #No looping or chunking needed because file size matches format exactly
    #use when file was written with a single struct.pack() call
    #Example format: 'if' -> (int, float)
    with open("file.bin", 'rb') as file:
        byte_data = file.read()

        #unpack turns raw bytes back into tuple like (10, 3.5) above
        data = struct.unpack("if", byte_data)
        print(data)


def chunk_based_reading():
    #Read a binary file containing multiple fixed-size records
    #Uses a struct.calcsize() to determine record size in bytes
    #Splits byte stream into chunks of equal size
    #Each chunk is unpacked individually
    #Use when file contains repeated struct.pack() entries
    #Example format: "<iid" -> (int, int, double)

    """ What this function is doing:
        1. define format (< = endian / i = int / d = double)
        2. get chunk size (Calculate how many bytes to read)
        3. read file as bytes
        4. split into chunks
        5. unpack each chunk
        """
    fmt ="<iid"
    chunk_size = struct.calcsize(fmt)

    with open("file.bin", 'rb') as file:
        byte_data = file.read()

        for i in range(0, len(byte_data), chunk_size):
            chunk = byte_data[i:i+chunk_size]
            data = struct.unpack(fmt, chunk)
            print(data)

