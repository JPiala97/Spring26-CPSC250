"""
Your tasks
Part 1 — Read the file
Read the CSV file
Store ONLY the scores (second column)
Convert them to integers

Part 2 — Convert to NumPy
Convert the list of scores into a NumPy array

Part 3 — Compute
Using NumPy, find:
Mean score
Maximum score
All scores greater than 85
"""

import os
import csv
import numpy as np

def read_data(file_path):
    scores = []
    with open(file_path) as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=',')

        for row in csv_reader:
            if not row:
                continue
            if len(row) < 2:
                continue
            if row[0].strip().startswith('#'):
                continue

            first = row[0].strip()

            if row[1].isdigit():
                second = int(row[1])
            else:
                continue

            scores.append(second)
        return scores

if __name__ == '__main__':
    element_file_path = os.path.join('data', 'scores.csv')
    data = read_data(element_file_path)

    new_scores = np.array(data)

    print(f"Scores mean: {np.mean(new_scores)}")
    print(f"Scores max: {np.max(new_scores)}")

    gt = new_scores[new_scores > 85]
    print(gt)