def power_raiser(n):
    def raise_power(x):
        return x**n
    return raise_power  


square = power_raiser(2) 
cube=power_raiser(3)
print(square(5))  # Output: 25
print(cube(4))    # Output: 27    












      