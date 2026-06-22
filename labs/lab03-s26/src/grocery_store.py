"""
Practice with lists, tuples, dictionary, and strings


@author <Your Name Here>
@version <Date Here>

"""



def stock():
    """
    Returns the dictionary reference with key:value pairs
    described in README
    :return: reference to a dictionary object
    """
    return {"pink lady apple": 2.99,
        "honeycrisp apple": 3.99,
        "eggs": 1.29,
        "bananas": 3.99,
        "milk": 4.59,
        "ground beef": 8.99,
        "cheerios": 3.69}


def shop(stock_dict, grocery_list):
    """
    Calculate total cost of shopping trip

    See the README for description of the output

    :param stock_dict:  dictionary containing grocery stock with item_name:price_per_quantity pairs
    :param grocery_list:  list of tuples of [(item_name1, quantity1), (item_name2, quantity2),... ]
    :return: tuple with (total, receipt, out_of_stock_list)
    """
    total_cost = 0.0
    no_stock = []
    receipt_lines = []

    for item, qty in grocery_list:
        if item in stock_dict:
            price = stock_dict[item]
            subtotal = price * qty
            total_cost += subtotal

            receipt_lines.append(f"{item:<20} $ {subtotal:6.2f}")

        else:
            no_stock.append(item)

    receipt_lines.append(f"{'':<20} {'______'}")
    receipt_lines.append(f"{'total':<20} $ {total_cost:6.2f}")

    receipt = "\n".join(receipt_lines)

    return total_cost, receipt, no_stock





if __name__ == '__main__':


    print(" Example usage of stock() and shop() :")

    # Get the stock dictionary as defined in README
    store_stock = stock()
    print(" Stock : ", store_stock)

    # Define a grocery list
    grocery_list = [("honeycrisp apple", 2), ("milk", 1), ("dog food", 1)]
    print("Shopping list: ", grocery_list)

    # Do the shopping
    total, receipt, out_of_stock = shop(store_stock, grocery_list)
    print(" Total=", total)
    print(receipt)
    print(" Out of stock: ", out_of_stock)
