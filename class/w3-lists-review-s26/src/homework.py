"""
Week 3 homework

@author <Your Name Here>
@version <date here>
"""

# Write one function to "Intermingle Lists" given two lists.
#
# So given [1, 2, 3] and [A, B, C], you generate a *new* list that contains [1, A, 2, B, 3, C].
#
# Your code should be able to handle the case where either list is shorter than the other,
# but is a list
#
# If either list is defined as `None`, then just return a (shallow) copy of the other list.
#
# Code incrementally
#   1) Solve case for two lists the same size (this is 50 % points)
#   2) Solve for different size lists (25% of points)
#   3) Solve for not valid lists  (25% of points)
#
#  Commit and push after each increment is working
#  Re-committed and re-pushed to send to CRN 8310

def intermingle_lists(list1, list2):
    if list1 is None and list2 is None:
        return None
    elif list1 is None:
        return list2.copy()
    elif list2 is None:
        return list1.copy()

    final_list = []
    short = min(len(list1), len(list2))

    for item in range(short):
        final_list.append(list1[item])
        final_list.append(list2[item])
    if len(list1) > short:
        final_list.extend(list1[short:])
    elif len(list2) > short:
        final_list.extend(list2[short:])


    return final_list


if __name__ == "__main__":
    # Demonstration code - no need to modify this
    #  And yes, following PEP8 this is how you should name your function
    first = [1, 2, 3]
    second = ['A', 'B', 'C']
    intermingled = intermingle_lists(first, second)

    print("Same list lengths should work: ")
    print(f" first = {first} - should be unchanged!")
    print(f"second = {second} - should be unchanged!")
    print(f"mingled= {intermingled} - should be [1, A, 2, B, 3, C]")

    print("Different lengths should work as well:")
    third = ['A', 'B', 'C', 'D', 'E']
    mingled2 = intermingle_lists(first, third)

    print(f" first = {first} - should be unchanged!")
    print(f" third = {third} - should be unchanged!")
    print(f"mingled= {mingled2} - should be [1, A, 2, B, 3, C, D, E]")
