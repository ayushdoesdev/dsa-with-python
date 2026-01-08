"""
Check if a number is a power of another number
x = 10
y = 1

check if y comes to the power of x
means x ^ 0 = 1

x = 10, y = 1000
x  ^ 3 = 1000

x = 10, y = 1001
never mets -> False
"""

def check_if_number_is_power():
    x = 10; y = 1

    if y == 1:
        print(f"Power is {0}")  # bcoz anything to the power zero is one
        return

    power = 1
    while power < y:
        power *= x
    
    print(f"{y} is {"the power" if power == y \
        else "not the power"} of {x}" \
    )
    return
    
    

