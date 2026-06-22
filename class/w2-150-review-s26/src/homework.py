"""
Homework - Do this individually

@author <Jasper Piala>
@version <1/26/2026>
"""

#resubmit to 8310

def split_emails(list_of_emails):
    """
    This function should take in a list of email addresses and split them
    by the "@" symbol and return a new list of usernames

    :param list_of_emails: a list of email addresses formatted like first.last.YY@domain.edu
    :return: usernames: List of usernames formatted like first.last.YY
    """
    user = []
    for email in list_of_emails:
        user.append(email.split("@")[0])
    return user


def create_email_headers(usernames):
    """
    This function should take in a list of usernames in the first.last.YY format
    and return a list of email greetings.
    In order to properly create an email greeting you will need to split the
    username into the first and last name components.
    Note: You should capitalize the first letter in each name!
    The format for the greeting should be "Dear Firstname Lastname,"
    (Don't forget the comma!)

    :param usernames: usernames: a list of usernames formatted like first.last.YY
    :return: email_headers: a list of email headers formatted like "Dear Christopher Newport,"
    """

    head = []
    for username in usernames:
        div = username.split(".")
        first_name = div[0].capitalize()
        last_name = div[1].capitalize()
        head.append(f'Dear {first_name} {last_name},')

    return head





def create_email_addresses(names):
    """
    This function will take in a list of names and will return email addresses
    with first.last.19@cnu.edu formatting.
    Note: Make sure to use the .lower() function to change the first and
     last names to all lower case!

    :param names: a list of names where the first and last name are space
    separated like example: "Bilbo Baggins"
    :return: email_addresses: a list of properly formatted
                                    email addresses first.last.19@cnu.edu
    """

    email_address = []
    for name in names:
        first, last = name.split()
        email = f'{first.lower()}.{last.lower()}.19@cnu.edu'
        email_address.append(email)

    return email_address



if __name__ == "__main__":

    # Constant uses UPPER_CASE style
    NAMES = ["Anna Welch", "Victor Miller", "Isaac Paige", "Carl Wilkins",
             "Elizabeth Randall", "Karen Pullman", "Sebastian Paterson",
             "Ava Powell", "Keith Fisher", "Nicholas Lawrence"]
    print(create_email_headers(split_emails(create_email_addresses(NAMES))))
    ADDRESSES = create_email_addresses(NAMES) # this is constant so UPPER_CASE style
    for address in ADDRESSES:
        print(address[:])