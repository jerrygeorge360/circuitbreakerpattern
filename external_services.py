import random


def fragile_function():
    if not random.choice([True,False]):
        print('Ok')
    else:
        print('Failed')
        raise Exception('sample exception')

fragile_function()