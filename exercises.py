from functools import reduce # for 7
# 1
calculate_area_triangle = lambda h, w: h * w / 2
print("Exercise 1:", calculate_area_triangle(10, 5))
# 2
apply_discount = lambda num, dis: num - (num * dis / 100)
print("Exercise 2:", apply_discount(100, 25))
# 3 
def convert_temperature(num, unit): 
    if unit == "C":
        return (num * 9/5) + 32
    elif unit == "F":
        return (num - 32) * 5/9
print('Exercise 3: Convert 0°C to Fahrenheit:', convert_temperature(0, 'C'))
print('Exercise 3: Convert 32°F to Celsius:', convert_temperature(32, 'F'))
# 4 
sum_to = lambda n : (n*(n+1))/2
print('Exercise 4:', sum_to(6))
# 5
largest = lambda x,y,z : max(x,y,z)
print('Exercise 5:', largest(1, 2, 3))
# 6
calculate_tip = lambda bill, tip: int(bill*tip/100)
print('Exercise 6:', calculate_tip(50, 20))
# 7
# def product (*args) :
#     all = 1
#     for i in args :
#         all*=i
#     return all
product = lambda *args : reduce(lambda x,y: x*y, args)
print('Exercise 7:', product(2, 5, 5))
# 8 
def basic_calculator (x, y, operation) :
    if operation == "add":
        return x+y
    elif operation == "subtract":
        return x-y
    elif operation == "multiply":
        return x*y
    elif operation == "divide":
        return x/y
    else:
        print("wrong operation.")
print('Exercise 8 Result:', basic_calculator(10, 5, "subtract"))