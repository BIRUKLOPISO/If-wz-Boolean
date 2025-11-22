# Try to get different results by changing the values in the variables.
number = False
is_tall = True

if number or is_tall:
    print("You won!")
elif number and is_tall:
    print('Target has been achieved. Congratulations!!!')
elif number or not (is_tall):
    print("You got one!")
else:
    print("You lost!")
