"""
Practice with lists and dictionaries


@author Your Name
@version 2025-09-12

"""


def calc_grade(grade_dict):
    """
    Given a dictionary of grades using an integer or float for each exam,
    and a list of integer/floats for weekly homework and zybooks.

    Required keys in grade_dict:
        weekly, zybooks, exam1, exam2, exam3, final

    Do this with basic CPSC150 tools, or basic math methods.

    :return: overall numeric grade according to the CPSC 250 lecture syllabus.

    """
    week = grade_dict["weekly"]
    zyb = grade_dict["zybooks"]


    gr_exam1 = grade_dict["exam1"] * 0.10
    gr_exam2 = grade_dict["exam2"] * 0.175
    gr_exam3 = grade_dict["exam3"] * 0.175
    gr_fin = grade_dict["final"] * 0.25
    gr_week = sum(week) / len(week) * 0.20
    gr_zyb = sum(zyb)  / len(zyb) * 0.10

    total_grade = gr_exam1 + gr_exam2 + gr_exam3 + gr_fin + gr_week + gr_zyb


    return total_grade

def letter_grade(grade):
    """
    Return letter grade (upper case) with +/-.

    Assume x0.0 - x2.999 is minus
           x3.0 - x6.999 is plain letter
           x7.0 - x9.999 is plus

    Base letters:
        [90-100] A
        [80-89]  B
        [70-79]  C
        [60-69]  D
        [<60]    F (no +/- for F)

    :return: letter grade as string
    """
    if grade < 0:
        grade = 0
    elif grade > 100:
        grade = 100

    if grade >= 97:
        return "A+"
    elif grade >= 93:
        return "A"
    elif grade >= 90:
        return "A-"
    elif grade >= 87:
        return "B+"
    elif grade >= 83:
        return "B"
    elif grade >= 80:
        return "B-"
    elif grade >= 77:
        return "C+"
    elif grade >= 73:
        return "C"
    elif grade >= 70:
        return "C-"
    elif grade >= 67:
        return "D+"
    elif grade >= 63:
        return "D"
    elif grade >= 60:
        return "D-"
    else:
        return "F"

if __name__=='__main__':
    stud1 = {"weekly":[100, 90, 80], "zybooks":[100, 100, 80], "exam1":80, "exam2":91, "exam3":86, "final":93}
    stud1_calc = calc_grade(stud1)
    print(f"Student 1: Joseph {stud1_calc}")
    print(f"Student 1: Joseph has a {letter_grade(stud1_calc)}")

    stud2 = {"weekly":[85, 75, 90], "zybooks":[100, 100, 100], "exam1":73, "exam2":81, "exam3":93, "final":91}
    stud2_calc = calc_grade(stud2)
    print(f"Student 2: Marta {stud2_calc}")
    print(f"Student 2: Marta has a {letter_grade(stud2_calc)}")

    stud3 = {"weekly":[65, 71, 74], "zybooks":[100, 85, 95], "exam1":70, "exam2":86, "exam3":79, "final":90}
    stud3_calc = calc_grade(stud3)
    print(f"Student 3: Evan {stud3_calc}")
    print(f"Student 3: Evan has a {letter_grade(stud3_calc)}")

    stud4 = {"weekly":[30, 40, 90], "zybooks":[100, 75, 95], "exam1":45, "exam2":68, "exam3":59, "final":61}
    stud4_calc = calc_grade(stud4)
    print(f"Student 4: Dino {stud4_calc}")
    print(f"Student 4: Dino has a {letter_grade(stud4_calc)}")

    stud5 = {"weekly":[100, 100, 90], "zybooks":[100, 100, 95], "exam1":100, "exam2":98, "exam3":99, "final":98}
    stud5_calc = calc_grade(stud5)
    print(f'Student 5: Diana {stud5_calc}')
    print(f"Student 5: Diana has a {letter_grade(stud5_calc)}")

# create an instance of dictionary with grades
#   Given a dictionary of grades using an integer or float for each exam,
#   and a list of integer/floats for weekly homework and zybooks.
#
#    Required keys in grade_dict:
#      weekly, zybooks, exam1, exam2, exam3, final

# Test calc_grade and letter grade


# After passing the basic tests, then
# create a dictionary of dictionary with grades
# Use a made up student name as key, and dictionary of grades as value.
# Then, for each student print a table of test grades and averages of weekly/zybooks,
# weighted grade, and letter grade
