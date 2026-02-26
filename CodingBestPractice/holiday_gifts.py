'''Module to calculate the total price of gifts that cost less than $25 after tax.
Author: Shaady Khatab
Date: 12/12/2024
'''

# your task is to clean this script in
# a way that uses the code as a single function
# that takes a path and returns the total_price variable
# that meets pep8 standards and receives a 10 score using pylint

import time
import numpy as np


def calculate_total_gift_price(file_path):
    """Calculate the total price of gifts that cost less than $25 after tax.

    Args:
        file_path (str): The path to the text file containing gift costs.

    Returns:
        float: The total price of gifts after tax.
    """
    with open(file_path) as file:
        gift_costs = file.read().split('\n')

    gift_costs = np.array(gift_costs).astype(int)  # convert string to int

    start = time.time()

    total_price = 0
    for cost in gift_costs:
        if cost < 25:
            total_price += cost * 1.08  # add cost after tax

    print(total_price)
    print('Duration: {} seconds'.format(time.time() - start))

    start = time.time()

    total_price = (gift_costs[gift_costs < 25]).sum() * 1.08
    print(total_price)
    print('Duration: {} seconds'.format(time.time() - start))
    return total_price


if __name__ == "__main__":
    price = calculate_total_gift_price("gift_costs.txt")
    print(price)
