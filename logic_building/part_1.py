# Check even or odd

def is_even_odd(a: int):
    print("native_approch: ", a % 2 == 0)

    # Note: Bitwise operators are extremely fast and efficient because they operate directly at the binary level, making them significantly faster than arithmetic or logical operations.
    print("efficient_approach: ", (a & 1) == 0)


def print_multiplication_table(a: int):
    for x in range(1, 11):
        print(f"{a} x {x}: ", a*x)


def print_multiplication_table_recursion(a, b = 1):
    if b > 10: return
    print(f"{a} x {b}: ", a*b)
    print_multiplication_table_recursion(a, b+1)


def sum_of_natural_numbers(n: int):
    method_1 = sum([x for x in range(1, n + 1)])
    print(method_1)

    # by loop
    sum_1 = 1
    for i in range(2, n+1):
        sum_1 += i
    print(sum_1)

    formula = n * (n + 1) // 2
    print(formula)


def sum_of_natural_numbers_recursion(n, start = 0, n_sum = 0):
    if start > n:
        print(n_sum)
        return
    n_sum += start
    sum_of_natural_numbers_recursion(n, start + 1, n_sum)


def sum_of_natural_numbers_recursion_2(n):
    def find_sum(n):
        if n == 1: 
            return 1
        return n +  find_sum(n - 1)
    print(find_sum(n))


def sum_of_squares_of_first_n(n):
    # sum_n = sum([x**2 for x in range(1, n+1)])
    # print(sum_n)

    # using formula -> (n * (n + 1) * (2 * n + 1)) / 6
    formula = (n * (n + 1) * (2 * n + 1)) // 6
    print(formula)

    # to avoid the overflow -> /6 = /(3 x 2)
    formula_2 = ((n * (n + 1)) // 2) * (2 * n + 1) // 3
    print(formula_2)


def swap_two_numbers():
    a = 10; b = 99
    
    # swap 1
    a, b = b, a
    print("a is:", a, "and b is:", b)

    # arithmetic operations 
    """
    a  = a + b = 10 + 20 = 30; b = 20
    b = a - b = 30 - 20 = 10, a = 30
    a = a - b = 30 - 10 = 20
    
    """
    a = a + b
    b = a - b
    a = a - b
    print("a is:", a, "and b is:", b)

    # Using bitwise XOR
    a = a ^ b
    b = a ^ b
    a = a ^ b
    print("a is:", a, "and b is:", b)


def closest_to_n_div_by_m():
    n = 13; m = 4
    # n = -15; m = 6
    """Check from n-m to n+m, Because the closest number divisible by m must be within 
        ±|m| of n.
    take down the difference to know how far i is from n
    Compare the best fount with previous one we need to take the closest and if there are more than two values then take the max absolute value
    """

    closest = 0
    min_difference = float("inf")
    for i in range(n - abs(m), (n + abs(m) + 1)):
        if i % m == 0:
            difference = abs(n - i)
            if (difference < min_difference) \
                or (difference == min_difference \
                    and abs(i) > abs(closest)):
                closest = i
                min_difference = difference
    print(closest)


    # Expected way using formula
    """
    q = m // m -> quotient
    the first closest will be n * m
    if n * m is positive then store into n2 = (m * (q + 1)) else (m * (q - 1))
    compare n - n1 < n - n2 and return n1
    else n2
    """
    q = n // m; n1 = m * q
    n2 = (m * (q + 1)) if n * m > 0 else (m * (q - 1))
    closest = n1 if abs(n - n1) < abs(n - n2) else n2
    print(closest)


def find_opposite_dice_side():
    """when you get the side, subtract it by 7"""
    side = 2
    op_side = 7 - side
    print(op_side)


"""
a1 = 2, a2 = 3, n = 4
2, 3, 4, 5

diff = abs(2-3) = 1
for i till 2, n + 1:
    a2 +=  diff

"""
def nth_term_AP():

    a1 = 1; a2 = 5; n = 10

    diff = a2 - a1
    nth_term_1 = a2
    ls = []
    for _ in range(3, n + 1):
        nth_term_1 += diff

    print(nth_term_1)

    # formula based
    """
    d = (a2 - a1)
    nth_term = a1 + (n - 1) * d
    """
    nth_term = a1 + (n - 1) * (a2 - a1)
    print(nth_term)



    

    






    
    