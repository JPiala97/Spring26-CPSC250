"""
Print all children of BaseException
Indent children relative to their parents
"""

def get_children(children, prefix = ""):
    for child in children:
        print(prefix, child.__name__)
        grand_children = child.__subclasses__()
        if len(grand_children) > 0:
            get_children(grand_children, prefix = prefix+"")

if __name__ == "__main__":

    print("<--define exception relations")
    get_children([BaseException])
