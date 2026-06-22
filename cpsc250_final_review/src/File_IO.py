import os
import csv

def read_student_scores(file_path):
    scores = []
    with open(file_path) as csvfile:
        reader = csv.reader(csvfile, delimiter=',')

        for row in reader:
            #skip completely empty rows (prevents IndexError)
            if not row:
                continue
            #Checks there's at least 2 columns before indexing
            if len(row) < 2:
                continue
            #Skips any rows with spaces or whitespaces and skips comment lines starting with '#'
            if row[0].strip().startswith('#'):
                continue
            #Skip rows with empty or whitespace only names
            # strip.() func removes leading/trailing whitespace to check if the value is actually empty, if so skip
            if row[0].strip() == "":
                continue
            if row[1].strip() == "":
                continue


            first = row[0]

            # Returns True only if all chars are digits (no letters, symbols, or spaces)
            if row[1].isdigit():
                second = int(row[1])
            else:
                continue

            """Exception Handling will also work: 
            
            Try: 
                first = row[0]
                second = int(row[1])
            except IndexError, ValueError:
                continue   
            """

            scores.append([first, second])
        return scores


def write_student_scores(file_path, scores):
    with open(file_path, 'w') as file:
        writer = csv.writer(file, delimiter=',')

        for score in scores:
            writer.writerow(score)



if __name__ == '__main__':
    #Instructing where to get the existing file to read
    element_file_path = os.path.join('data', 'student_scores.csv')
    #Calls the read func to use the exisitng file
    student_scores = read_student_scores(element_file_path)

    for score in student_scores:
        print(score)

    # New file path to direct where to place new written file
    new_file_path = os.path.join('data', 'new_student_scores.csv')
    # Calls the write functions to write on the new file path
    write_student_scores(new_file_path, student_scores)


