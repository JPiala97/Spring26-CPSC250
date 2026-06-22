"""Try Exception Handling:

Try:
   #Risky Code
except ValueError:
    continue
except IndexError:
    continue


"""

# Except Value the catches all types of errors
try:
    x = int("abc")
except:
    print("Something went wrong")

# Specific Error calling
try:
    x = int("abc")
except ValueError:
    print("Something went wrong")

#ValueError: wrong value for conversion "abc" -> int
#IndexError: list index doesn't exist
#TypeError: "5" + 2 ("str" can't interact w/ int)
#ZeroDivisionError: division by 0

# Raise: used to manually trigger an exception
# Raise stops the program immediately if not caught within an exception
"""
age = -5
if age < 0:
    raise ValueError("Age is less than 0")

def set_score(score):
    if score < 0 or score > 100:
        raise ValueError("Score must be 0 - 100")  #Triggering exception if outside 0-100
    return score
"""

#_____________________________________________________#
"""
TASK

Write a Python program that:

Part 1 — File Input
Reads the CSV file
Skips empty lines
Splits each row into:
name
score
Part 2 — Error Handling

For each score:

If the score is not an integer → handle using try/except
If the score is NOT between 0 and 100 → use raise ValueError
Part 3 — Output
Print valid entries only in this format:
Alice 90
Bob 105 → INVALID (handled)
Charlie 80
Dave → INVALID (raised)
Eve → INVALID (handled)
"""
import os
import csv

def read_scores(file_path):
    scores = []
    with open(file_path) as csvfile:
        csvreader = csv.reader(csvfile, delimiter=',')
        for row in csvreader:
            try:
                if not row:
                    continue
                if len(row) < 2:
                    continue
                if row[0].strip().startswith("#"):
                    continue

                name = row[0]

                try:
                    score = int(row[1])
                except ValueError:
                    print(name, " -> INVALID SCORE (HANDLED)")
                    continue

                if score < 0 or score > 100:
                    raise ValueError("Score must be 0 - 100")

                scores.append([name, score])

            except (ValueError, IndexError):
                print(name, "-> INVALID SCORE")

        return scores

if __name__ == "__main__":
    element_file_path = os.path.join('data', 'scores.csv')
    scores = read_scores(element_file_path)

    for name, score in scores:
        print(name, score)