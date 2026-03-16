def divide_vals(numerator, denominator):
    '''
    Args:
        numerator: (float) numerator of fraction
        denominator: (float) denominator of fraction

    Returns:
        fraction_val: (float) numerator/denominator
    '''
    # try to return the fraction but if the denominator is zero
    # catch the error and return a string saying: 
    # "denominator cannot be zero"
    try:
        print(numerator / denominator)
        return numerator / denominator
        
    except ZeroDivisionError as zde:
        return "denominator cannot be zero: " + str(zde)


def num_words(text):
    '''
    Args:
        text: (string) string of words

    Returns:
        num_words: (int) number of words in the string
    '''
    # try to split based on spaces and return num of words
    # but if text isnt a string return "text argument must be a string"
    try:
        words = text.split(" ")
        print(len(words))
        return len(words)
    except AttributeError as ae:
        return "text argument must be a string: " + str(ae)