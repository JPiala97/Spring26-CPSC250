"""
We define a comboSuite to combine multiple test files into a single test file
to execute.

Students - DO NOT MODIFY THIS FILE!

"""
import unittest
import sys


def grade_repo(args):
    """
    Define the project grader for specific files
    """

    try:
        from cpsc250_grader import score_unit_tests, score_style
    except Exception:
        print("CPSC 250 Grader not enabled on this system!")
        return -1


    """
    Customize this list of tests and files for each week
    """
    from tests import test_copy_list
    from tests import test_list_methods
    from tests import test_homework

    weekly_score = score_unit_tests([test_list_methods.TestListMethods,
                                     test_copy_list.TestCopyList])

    hw_score = score_unit_tests([test_homework.TestHomework])

    # Style checking
    if weekly_score > 50.0 and hw_score > 50.0:
        style_score = score_style(["src/list_methods.py",
                                   "src/homework.py",
                                   "src/copy_list.py"])
    else:
        print(" Ignore style points until you get at least 50% on correctness!")
        style_score = 0.0

    final_grade = 0.10*style_score + 0.45*weekly_score + 0.45*hw_score # No separate HW grade for lab

    # For lab with 70 + 30 participation
    print(f"#Final grade = {final_grade:6.1f} of 70 + Participation (style={style_score:6.1f}, correctness=({weekly_score:6.1f}, {hw_score:6.1f}) )")

    # try:  # Not used f23
    #     import cpsc250_grade_logger
    #     cpsc250_grade_logger.log_grades(args, style_score, weekly_score, hw_score, final_grade)
    # except Exception:
    #     print("CPSC 250 Grade Logger is not enabled on this system!")

    return final_grade

if __name__ == "__main__":

    # Usage:
    # PYTHONPATH=. python3 $UNITTEST $GITLAB_USER_LOGIN $CI_PROJECT_NAME $CI_COMMIT_SHORT_SHA $CI_COMMIT_TIMESTAMP $CI_PIPELINE_CREATED_AT $CI_COMMIT_AUTHOR
    # At least user is required!
    #print(sys.argv)
    if grade_repo(sys.argv[1:]) < 95: # For lecture with 10% style, 45, 45 grading
        # Give an X on Gitlab CI page
        sys.exit(-1)  # Some grading error to fix
