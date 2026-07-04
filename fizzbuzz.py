def get_output(number):
    if number % 3 == 0 and number % 5 == 0:
        return f"{number} fizzbuzz"
    elif number % 3 == 0:
        return f"{number} fizz"
    elif number % 5 == 0:
        return f"{number} buzz"
    else:
        return str(number)


for i in range(1, 101):
    print(get_output(i))