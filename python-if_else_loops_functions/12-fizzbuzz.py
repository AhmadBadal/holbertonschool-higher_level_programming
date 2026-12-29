#!/usr/bin/python3
def fizzbuzz():
    for number in range(1, 101):
        if number % 3 == 0:
            print("Fizz")
        elif number % 5 == 0:
            print("Buzz")
        elif number % 15 == 0:
            print("FizzBuzz")
        else:
            print
cat << 'EOF' > 12-fizzbuzz.py
#!/usr/bin/python3
def fizzbuzz():
    for number in range(1, 101):
        if number % 3 == 0:
            print("Fizz", end=" ")
        elif number % 5 == 0:
            print("Buzz", end=" ")
        elif number % 15 == 0:
            print("FizzBuzz", end=" ")
        else:
            print(number, end=" " )
