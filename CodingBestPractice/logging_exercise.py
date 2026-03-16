'''
module to practice logging in python
'''
## STEPS TO COMPLETE ##
# 1. import logging
# 2. set up config file for logging called `results.log`
# 3. add try except with logging for success or error
#    in relation to checking the types of a and b
# 4. check to see that log is created and populated correctly
#    should have error for first function and success for
#    the second
# 5. use pylint and autopep8 to make changes
#    and receive 10/10 pep8 score
import logging

logging.basicConfig(
    filename = './results.log',
    level = logging.INFO,
    filemode = 'w',
    format = '%(name)s - %(levelname)s - %(message)s'
)

def sum_vals(a_int, b_int):
    '''
    Args:
        a_int: (int)
        b_int: (int)
    Return:
        a_int + b_int (int)
    '''
    try:
        if not isinstance(a_int, int) or not isinstance(b_int, int):
            raise TypeError("Both a and b must be integers")
        logging.info("Successfully added %s and %s",a_int, b_int)
        return a_int+b_int
    except TypeError as t_e:
        logging.error("Error in sum_vals: %s", str(t_e))

if __name__ == "__main__":
    sum_vals('no', 'way')
    sum_vals(4, 5)
