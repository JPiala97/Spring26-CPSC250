import os

#resubmit for 8310

def write_file(file_path, n):
    """
    Write a pattern that looks like this into a file with n number of lines

    Below is the result of make_pattern(file_path, 5)
    *
    ##
    ***
    ####
    *****

    :param file_path:
    :param n: Number of lines to follow this pattern
    :return:
    """
    with open(file_path, 'w') as f:
        for i in range(1, n + 1):
            if i % 2 != 0:
                char = '*'
            else:
                char = '#'
            line = char * i
            f.write(line + '\n')

    return n




def append_file(file_path, n):
    """
    Open a file and continue the pattern as seen above in the file. The pattern will be the same as in write_file().

        Note: Do not write a new file or you will not receive credit for the function.

        Note #2: You should be able to continue the pattern based on the last line only.
                 Meaning you should be able to continue the patter of a file that only has "*****\n" in it.

    :param file_path:
    :param n: Max number of lines
    :return: n_lines: number of lines written
    """
    #with open(file_path, 'a') as f:
        #lines = f.readlines()

    #current
    pass




def text_attributes(file_path):
    """
    Given a file_path of a valid text file return the number of characters and number of lines in a file.

    Note: Ignore newlines for the character count!

    :param file_path: File path with filename
    :return: tuple with number of characters and number of lines in that order
    """

    with open(file_path, 'r') as f:
        lines = f.readlines()

    num_lines = len(lines)
    num_chars = sum(len(line.strip()) for line in lines)

    return num_chars, num_lines




if __name__ == '__main__':
    # Write a pattern to a file
    write_file(os.path.join("data", "cpsc250.txt"), 5)
    print(write_file(os.path.join("data", "cpsc250.txt"), 5))
    # Append a pattern to a file
    n_lines = append_file(os.path.join("data", "cpsc250.txt"), 15)
    print(f"Number of lines written: {n_lines}")

    # Get the number of characters and lines in a file
    file_path = os.path.join("data", "fourier_dataset.txt")
    #chars, lines = text_attributes(file_path)
    #print(f"Number of characters: {chars}")
    #print(f"Number of lines: {lines}")
