# Product specification
"""
Implement a function satisfying the following specification.
Hint: it will be convenient to use lambda in the body of the implementation.
"""
def f(L1, L2):
    """
    A function that returns the sum of raising each element in L1 to the power of the element at the same index in L2.
    L1 and L2 lists of the same length of numbers.
    :param L1: a list of numbers.
    :param L2: another list of numbers.
    :return:
    """
    return sum(map((lambda x, y: x ** y), L1, L2))



print(f([1, 2], [2, 3]))
print(f([2, 3], [4, 2]))
