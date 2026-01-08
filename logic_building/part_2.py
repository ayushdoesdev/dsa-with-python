"""Sum of Digits of a Number

Input: n = 687
Output: 21
Explanation: The sum of its digits are: 6 + 8 + 7 = 21

Input: n = 12
Output: 3
Explanation: The sum of its digits are: 1 + 2 = 3

"""
def sum_of_digits():
    num = 12

    # as out previous method says get the last digit and then remove it
    sum_dig = 0
    
    while num != 0:
        last_digit = num % 10
        sum_dig += last_digit
        num //= 10
    
    print(sum_dig)


def sum_of_dig_recusion():
    def sum_of_dig(num):
        if num == 0:
            return 0
        return num % 10 + sum_of_dig(num // 10)
    print(sum_of_dig(687))


"""Write a program to reverse digits of a number

12345 -> 54321

last digit pick and put in 1st

last_digit = num%10
new_num += last_digit
num //= 10
if num // 10 != 0:
    new_num * 10

5*10=50 + 4...

"""

def rev_digits_of_num():
    num = 123098
    
    new_num = 0
    while num != 0:
        last_digit = num%10
        new_num += last_digit
        if num // 10 != 0:
            new_num *= 10
        num //= 10

    print(new_num)

"""
5
0 * 10 + 5
5

4
5 * 10 + 4 = 50 +4
54
"""
def rev_digits_of_num_2():
    num = 12345
    
    new_num = 0
    while num != 0:
        last_digit = num%10
        new_num = new_num*10 + last_digit
        num //= 10

    print(new_num)


def rev_digits_of_num_recursion():
    def reverse_digit(num, new_num = 0):
        if num == 0:
            return new_num
        return reverse_digit(num // 10, new_num*10 + num%10)
    print(reverse_digit(12345))


"""
** Check if number is prime or not

A prime is a natural number greater than 1 that has no positive divisors other than 1 and itself
"""
def prime_number_check():
    num = 17
    is_prime = True
    for x in range(2, num):
        if num % x == 0:
            is_prime = False
            break
    print(f"{num} is {"a prime" if is_prime else "not a prime"} number")


"""We can do the following optimizations: Instead of checking till n, we can check till √n because a larger factor of n must be a multiple of a smaller factor that has been already checked. The implementation of this method is as follows:"""
def prime_number_check_2():
    import math

    num = 17
    is_prime = True
    for x in range(2, int(math.sqrt(num)) + 1):
        if num % x == 0:
            is_prime = False
            break
    print(f"{num} is {"a prime" if is_prime else "not a prime"} number")


def check_is_prime():
    import math
    num = 15

    is_prime = True

    if num == 2 or num == 3:
        is_prime = True
    elif num <= 1 or num % 2 == 0 or num % 3 == 0:
        is_prime = False

    for i in range(5, int(math.sqrt(num)) + 1, 6):
        """this produces 5, 11, 17, ..so now check with
        +2 also, this will create
        5 & 7, 11 & 13
        and for others we have alreadt checked above in  
        %2 and %3
        """
        if num % i == 0 or (num % (i + 2)) == 0:
            is_prime = False
            break

    print(f"{num} is {"a prime" if is_prime else "not a prime"} number")
