from random import randint
# randint(a, b) produces a random number between a and b both inclusive

def generate(lower_bound, upper_bound, list_lower, list_upper):
    """
    Args:
        lower_bound: lower limit to the number of elements
        upper_bound: upper limit to the number of elements
        list_lower: lower limit to element values
        list_upper: upper limit to element values
    Returns: A list with all the elements in a random order
    """
    l = []
    for i in range(randint(lower_bound, upper_bound)):
        l.append(randint(list_lower, list_upper))
    return l